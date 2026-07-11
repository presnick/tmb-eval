"""In-app exporter: raw DB query rows -> canonical `inapp-eval-1`.

This is the in-app analogue of `sway_adapter`: the *only* module that knows DB
shape. It maps `B1 -> B` (dropping `B2`), coerces the stringified JSONB answer
values via a `Number()`-equivalent, salted-hashes the referral id into `user_ref`,
optionally joins an approved Registrar demographic pull (§4.4), and routes through
`canonical.finalize_inapp` so the anonymized `user_ref` ordering and full
validation are applied in one place.

`queries.sql` produces the raw rows; this module produces canonical. Downstream
analysis never sees either the DB or this module — only the validated canonical
object.

Raw query-row contract (one dict per participant who at least started; the shape
`queries.sql` must SELECT):

    {
      "user_ref_raw":     "<referral id: uniqname/email>",  # plaintext, hashed here
      "assignment_group": "A" | "B1" | "B2",                # raw DB value
      "started":          True/False,
      "completed":        True/False,
      "peer_agreement_raw":       "73"  | None,             # stringified 0-100 or NULL
      "in_class_comfort_raw":     "4"   | None,             # stringified 1-5 or NULL
      "out_of_class_seeking_raw": "5"   | None,
      "recommend_raw":            "5"   | None,             # satisfaction 1-5 (both arms), §4.2
    }

The `*_raw` values are exactly what `answers->>'{stage}/{block}/{stepId}'` returns:
a stringified number, or NULL when unanswered. `queries.sql` selects the arm-timed
evaluation keys (arm A `introduction/pre-survey/…`, arm B `conclusion/post-survey/…`)
and the universal `conclusion/post-survey/recommend` satisfaction key, and excludes
test/staff accounts.

**Registrar demographic join (§4.4, conditional).** `export_inapp` accepts an
optional `registrar` mapping — {raw referral id → raw demographic record} from an
IRB + data-steward-approved pull — and joins it BEFORE de-identification (the raw
referral id is the join key and is never emitted). When present, every participant
carries a canonical `demographics` dict (fields null for a non-match); when absent,
no participant carries the key and the demographic tiers no-op. The raw demographic
record uses provisional RO field names; only canonical fields are emitted, so a
missing field degrades to null rather than breaking the export.
"""

from __future__ import annotations

import hashlib
from typing import Any

import canonical

# Raw arm -> canonical arm. B2 is unassigned legacy (plan §2.4) and is dropped.
_ARM_MAP = {"A": "A", "B1": "B", "B2": None}

# Raw query-row key -> canonical response key.
_RESPONSE_FIELDS = {
    "peer_agreement_raw": canonical.PEER_ITEM,
    "in_class_comfort_raw": "in_class_comfort",
    "out_of_class_seeking_raw": "out_of_class_seeking",
}

# Raw registrar record key -> canonical demographic field, for the pass-through
# (non-race) fields. Race is coded separately (raw label → race5 + urm) because it
# yields two canonical fields. Field names are provisional until the RO file lands;
# a missing key degrades to null (canonical.code_* / .get handle absence).
_REGISTRAR_SEX_KEY = "sex"
_REGISTRAR_RACE_KEY = "race"
_REGISTRAR_INTL_KEY = "intl"
_REGISTRAR_FIRSTGEN_KEY = "first_gen"


def _code_demographics(raw: dict[str, Any] | None) -> dict[str, Any]:
    """Raw registrar record → canonical `demographics` dict. A missing record
    (no registrar match) yields an all-null dict; a missing field yields null."""
    raw = raw or {}
    sex = raw.get(_REGISTRAR_SEX_KEY)
    sex = sex if sex in canonical.SEX_VALUES else None
    race5, urm = canonical.code_race(raw.get(_REGISTRAR_RACE_KEY))
    intl = raw.get(_REGISTRAR_INTL_KEY)
    first_gen = raw.get(_REGISTRAR_FIRSTGEN_KEY)
    return {
        "sex": sex,
        "race5": race5,
        "urm": urm,
        "intl": bool(intl) if intl is not None else None,
        "first_gen": bool(first_gen) if first_gen is not None else None,
    }


def hash_user_ref(referral_id: str, salt: str) -> str:
    """Salted SHA-256 of the referral id. The Sway adapter applies the SAME hash
    to Sway's `user_ref` so the two canonical formats join. `salt` is a secret
    (env `ANONYMIZATION_SALT`); it is never emitted or logged."""
    if not referral_id:
        raise canonical.ValidationError("inapp_exporter: empty referral id")
    return hashlib.sha256(f"{salt}:{referral_id}".encode("utf-8")).hexdigest()


def _coerce_response(raw: Any, where: str) -> int | None:
    """`Number()`-equivalent: stringified number -> int; NULL/empty -> None.

    Validation of the resulting range is left to `canonical.validate_inapp`, so a
    bad DB value surfaces as a validation failure that stops the run rather than a
    silent coercion.
    """
    if raw is None:
        return None
    if isinstance(raw, bool):
        raise canonical.ValidationError(f"{where}: boolean is not a valid response")
    if isinstance(raw, int):
        return raw
    if isinstance(raw, str):
        s = raw.strip()
        if s == "":
            return None
        try:
            f = float(s)
        except ValueError as exc:
            raise canonical.ValidationError(f"{where}: non-numeric response {raw!r}") from exc
        if f != int(f):
            raise canonical.ValidationError(f"{where}: non-integer response {raw!r}")
        return int(f)
    raise canonical.ValidationError(f"{where}: unexpected response type {type(raw).__name__}")


def export_inapp(
    raw_rows: list[dict[str, Any]],
    *,
    salt: str,
    cohort: str,
    generated_at: str,
    source: str = "db-export",
    registrar: dict[str, dict[str, Any]] | None = None,
) -> dict[str, Any]:
    """Transform raw query rows into a validated, de-ordered `inapp-eval-1` object.

    Rows whose arm maps to None (`B2`) are dropped. The result is sorted by the
    hashed `user_ref` (never DB/id order) and fully validated before return.

    `registrar`, when given, is a {raw referral id → raw demographic record} map
    from an approved Registrar pull (§4.4). It is joined on the raw referral id
    (before hashing) so every emitted participant carries a canonical
    `demographics` dict — null fields for a non-match. Omit it (the default) and no
    participant carries demographics, so the demographic tiers no-op.
    """
    join_demographics = registrar is not None
    participants: list[dict[str, Any]] = []
    for i, row in enumerate(raw_rows):
        where = f"raw_rows[{i}]"
        arm = _ARM_MAP.get(row.get("assignment_group"))
        if arm is None:
            # B2 (unassigned legacy) or an unexpected value: not part of the
            # two-arm design. B2 is dropped silently; anything else is an error.
            if row.get("assignment_group") == "B2":
                continue
            raise canonical.ValidationError(
                f"{where}.assignment_group: unexpected {row.get('assignment_group')!r}"
            )

        responses = {
            item: _coerce_response(row.get(raw_key), f"{where}.{raw_key}")
            for raw_key, item in _RESPONSE_FIELDS.items()
        }
        participant = {
            "user_ref": hash_user_ref(row["user_ref_raw"], salt),
            "arm": arm,
            "started": bool(row.get("started")),
            "completed": bool(row.get("completed")),
            "satisfaction": _coerce_response(row.get("recommend_raw"), f"{where}.recommend_raw"),
            "responses": responses,
        }
        if join_demographics:
            # Join on the RAW referral id, before it is hashed away.
            participant["demographics"] = _code_demographics(registrar.get(row["user_ref_raw"]))
        participants.append(participant)

    return canonical.finalize_inapp(
        participants,
        cohort=cohort,
        generated_at=generated_at,
        source=source,
    )
