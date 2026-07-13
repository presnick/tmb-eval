"""In-app exporter: raw DB query rows -> canonical `inapp-eval-1`.

This is the in-app analogue of `sway_adapter`: the *only* module that knows DB
shape. It maps `B1 -> B` (dropping `B2`), coerces the stringified JSONB answer
values via a `Number()`-equivalent, normalizes + salted-hashes the referral email
into `user_ref` (the same hash the Sway adapter applies, so the two formats join —
FB-7), optionally joins an approved Registrar demographic pull (§4.4), and routes
through `canonical.finalize_inapp` so the anonymized `user_ref` ordering and full
validation are applied in one place.

`queries.sql` produces the raw rows; this module produces canonical. Downstream
analysis never sees either the DB or this module — only the validated canonical
object.

Raw query-row contract (one dict per participant who at least started; the shape
`queries.sql` must SELECT):

    {
      "user_ref_raw":     "<referral email>",  # plaintext email, normalized+hashed here (FB-7)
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

# Raw registrar record key -> canonical demographic field. These are the actual RO
# column names as delivered (roster-2026-July7.csv); a missing key degrades to null.
# The raw label → canonical value coding lives in `canonical.code_*` (registered,
# §4.4) — this layer only names the columns and orchestrates.
_REGISTRAR_SEX_KEY = "Sex"
_REGISTRAR_RACE_KEY = "Ethnic Group Descrshort"
_REGISTRAR_INTL_KEY = "Citizenship Status Descrshort"
_REGISTRAR_FIRSTGEN_KEY = "First Gen Undergraduate Stdnt Ind"


def _code_demographics(raw: dict[str, Any] | None) -> dict[str, Any]:
    """Raw registrar record → canonical `demographics` dict. A missing record
    (no registrar match) yields an all-null dict; a missing/unrecognized field
    yields null. All value coding is delegated to the registered `canonical.code_*`
    helpers so the raw→canonical mapping is one auditable place."""
    raw = raw or {}
    race5, urm = canonical.code_race(raw.get(_REGISTRAR_RACE_KEY))
    return {
        "sex": canonical.code_sex(raw.get(_REGISTRAR_SEX_KEY)),
        "race5": race5,
        "urm": urm,
        "intl": canonical.code_intl(raw.get(_REGISTRAR_INTL_KEY)),
        "first_gen": canonical.code_first_gen(raw.get(_REGISTRAR_FIRSTGEN_KEY)),
    }


def hash_user_ref(referral_id: str, salt: str) -> str:
    """Normalize (trim + lowercase) and salted-hash the referral email into
    `user_ref`. Delegates to `canonical.hash_referral` so the Sway adapter hashes
    identically and the two canonical formats join by hash value (FB-7). `salt` is a
    secret (env `ANONYMIZATION_SALT`), required, and never emitted or logged."""
    return canonical.hash_referral(referral_id, salt, where="inapp_exporter")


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
            # Join on the RAW referral id, before it is hashed away. Match case-
            # insensitively (the registrar map is keyed lowercase) so an email
            # fallback id whose stored case differs still joins; the hash input
            # (user_ref_raw) is untouched, so `user_ref` identity is unaffected.
            ref = row["user_ref_raw"]
            rec = registrar.get(ref)
            if rec is None and isinstance(ref, str):
                rec = registrar.get(ref.lower())
            participant["demographics"] = _code_demographics(rec)
        participants.append(participant)

    return canonical.finalize_inapp(
        participants,
        cohort=cohort,
        generated_at=generated_at,
        source=source,
    )
