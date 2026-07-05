"""In-app exporter: raw DB query rows -> canonical `inapp-eval-1`.

This is the in-app analogue of `sway_adapter`: the *only* module that knows DB
shape. It maps `B1 -> B` (dropping `B2`), coerces the stringified JSONB answer
values via a `Number()`-equivalent, salted-hashes the referral id into `user_ref`,
and routes through `canonical.finalize_inapp` so the anonymized `user_ref` ordering
and full validation are applied in one place.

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
      "first_name_raw":   "Emily" | None,                   # transient: -> gender proxy, then DROPPED
      "peer_agreement_raw":       "73"  | None,             # stringified 0-100 or NULL
      "in_class_comfort_raw":     "4"   | None,             # stringified 1-5 or NULL
      "out_of_class_seeking_raw": "5"   | None,
    }

`first_name_raw` is used only to compute the coarse `gender_proxy` (§5.7) and is
never emitted — the canonical output carries the proxy, not the name.

The `*_raw` values are exactly what `answers->>'{stage}/survey/{stepId}'` returns:
a stringified number, or NULL when unanswered. `queries.sql` is responsible for the
`{stage}/survey/{stepId}` key selection (arm A: `introduction/...`, arm B:
`conclusion/...`) and for excluding test/staff accounts.
"""

from __future__ import annotations

import hashlib
from typing import Any

import gender_guesser.detector as _gg

import canonical

# Offline first-name -> gender dictionary (bundled in the package; no network).
# The coarse proxy of §5.7. gender-guesser returns female/male/mostly_*/andy/unknown;
# we map the leanings to F/M and unisex ("andy") + unclassified to "unknown".
_GENDER_DETECTOR = _gg.Detector(case_sensitive=False)
_GENDER_MAP = {
    "female": "F", "mostly_female": "F",
    "male": "M", "mostly_male": "M",
    "andy": "unknown", "unknown": "unknown",
}


def classify_gender(first_name: Any) -> str:
    """Coarse gender proxy from a first name (§5.7), fully offline. Noisy and
    differentially less accurate for unisex / non-Western names — suggestive only.
    The name is used transiently and never emitted downstream."""
    if not first_name or not isinstance(first_name, str) or not first_name.strip():
        return "unknown"
    token = first_name.strip().split()[0]
    return _GENDER_MAP.get(_GENDER_DETECTOR.get_gender(token), "unknown")

# Raw arm -> canonical arm. B2 is unassigned legacy (plan §2.4) and is dropped.
_ARM_MAP = {"A": "A", "B1": "B", "B2": None}

# Raw query-row key -> canonical response key.
_RESPONSE_FIELDS = {
    "peer_agreement_raw": canonical.PEER_ITEM,
    "in_class_comfort_raw": "in_class_comfort",
    "out_of_class_seeking_raw": "out_of_class_seeking",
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
) -> dict[str, Any]:
    """Transform raw query rows into a validated, de-ordered `inapp-eval-1` object.

    Rows whose arm maps to None (`B2`) are dropped. The result is sorted by the
    hashed `user_ref` (never DB/id order) and fully validated before return.
    """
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
        participants.append(
            {
                "user_ref": hash_user_ref(row["user_ref_raw"], salt),
                "arm": arm,
                "started": bool(row.get("started")),
                "completed": bool(row.get("completed")),
                # Transient name -> proxy; the name itself is never stored.
                "gender_proxy": classify_gender(row.get("first_name_raw")),
                "responses": responses,
            }
        )

    return canonical.finalize_inapp(
        participants,
        cohort=cohort,
        generated_at=generated_at,
        source=source,
    )
