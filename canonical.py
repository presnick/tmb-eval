"""Canonical data-exchange formats for the 2026 evaluation analysis.

This module owns the two frozen ingestion contracts (`inapp-eval-1` and
`sway-return-1`) described in FORMAT.md: their constants, their validators, and
the single helper that enforces the anonymized `user_ref` ordering on emit.

Everything downstream (decision_rule, comparisons, attrition, sway) consumes only
these validated canonical objects — it never sees DB shape or Sway's raw export.
"""

from __future__ import annotations

import hashlib
import json
import re
from typing import Any

# A hashed `user_ref` is a lowercase hex SHA-256 digest (64 chars). The two
# de-identified artifacts join by this value, and it is the ONLY identifier they
# retain — so a non-hex ref is a plaintext leak, not a valid canonical ref.
_HEX64_RE = re.compile(r"^[0-9a-f]{64}$")


def is_hashed_ref(ref: Any) -> bool:
    """True iff `ref` is a 64-char lowercase-hex SHA-256 digest (a de-identified
    `user_ref`). Used to guard against plaintext referral ids leaking into a
    canonical artifact."""
    return isinstance(ref, str) and bool(_HEX64_RE.match(ref))


def hash_referral(ref: Any, salt: str, *, where: str = "hash_referral") -> str:
    """Salted SHA-256 of a **normalized** (trim + lowercase) referral email — the
    join key between `inapp-eval-1` and `sway-return-1`. Both exporters MUST route
    through this so the two de-identified artifacts join by hash *value* regardless
    of which side produced them.

    `salt` is a secret (env `ANONYMIZATION_SALT`), never emitted or logged; an empty
    salt is a hard error because it would make the digest trivially reversible."""
    if not salt:
        raise ValidationError(f"{where}: empty anonymization salt")
    if not isinstance(ref, str) or not ref.strip():
        raise ValidationError(f"{where}: empty referral id")
    normalized = ref.strip().lower()
    return hashlib.sha256(f"{salt}:{normalized}".encode("utf-8")).hexdigest()

# ---------------------------------------------------------------------------
# Shared vocabulary (see FORMAT.md)
# ---------------------------------------------------------------------------

SCHEMA_INAPP = "inapp-eval-1"
SCHEMA_SWAY = "sway-return-1"

ARMS = ("A", "B")

# H1 is in-app only; the two engagement items appear in both formats.
PEER_ITEM = "peer_agreement"
ENGAGEMENT_ITEMS = ("in_class_comfort", "out_of_class_seeking")
INAPP_ITEMS = (PEER_ITEM,) + ENGAGEMENT_ITEMS

# Likert coding is fixed: 1 = Strongly disagree ... 5 = Strongly agree.
LIKERT_POINTS = (1, 2, 3, 4, 5)
LIKERT_KEYS = ("1", "2", "3", "4", "5")  # counts dict keys in sway-return-1
TOP_BOX = 5  # "Strongly agree"

PEER_MIN, PEER_MAX = 0, 100

INAPP_SOURCES = ("db-export", "simulate")

# Satisfaction ("recommend", §4.2) — the universal post-completion item
# ("Would you recommend this course…"), coded 1-5 like the engagement items.
# Present for completers of BOTH arms (they all reach the conclusion's
# `conclusion/post-survey/recommend` step), null otherwise. It is NOT one of the
# three evaluation constructs — it is carried per participant as an OPTIONAL,
# top-level field and analyzed only in the conditional demographic tiers
# (exploratory satisfaction-by-group, §5.7). Absent → treated as null downstream.
SATISFACTION_MIN, SATISFACTION_MAX = 1, 5

# ---------------------------------------------------------------------------
# Administrative demographics (§4.4) — CONDITIONAL on an IRB + data-steward-
# approved Registrar pull. The former name-inferred gender proxy is retired.
#
# Optional per participant, all-or-none across the cohort: when the registrar
# join was applied every participant carries a `demographics` dict (fields may
# still be null for a non-match / an unreleased field); when it was not, NO
# participant carries the key and every demographic tier no-ops. The primary
# H1–H5 pipeline never reads demographics, so it runs identically either way.
# ---------------------------------------------------------------------------

# Registrar sex (binary as recorded); null = missing / other / unknown.
SEX_VALUES = ("female", "male")

# Raw RO `Sex` code → canonical sex. The RO file records F/M and a rare "U"
# (unknown); anything not F/M (incl. "U", blank) → None (missing, complete-case
# excluded). Confirmed against roster-2026-July7.csv: {F, M, U}.
SEX_RAW_TO_CANON = {"F": "female", "M": "male"}

# 5-bucket race for the additive ANCOVA (§5.1a). Rare raw categories fold into
# "Other/Multiple" a priori. The *scheme* (these buckets + the URM membership
# set below) is registered now; the exact raw-label → bucket assignment is
# confirmed mechanically against the RO file when it lands (so it is not a DOF).
RACE5_VALUES = ("White", "Asian", "Black", "Hispanic", "Other/Multiple")

# Raw RO `Ethnic Group Descrshort` label → 5-bucket race. Reconciled mechanically
# against roster-2026-July7.csv observed values {White, Asian, Hispanic, Black,
# "2 or More", "Not Indic", "Native Amr", Hawaiian} — the registered "scheme" (§4.4)
# applied to the actual short labels (not a DOF). An unrecognized *non-empty* label
# still folds to "Other/Multiple" (the a-priori "rare → Other" rule); the explicit
# "not indicated" sentinel below is treated as missing, not a race.
RACE_RAW_TO_RACE5 = {
    "White": "White",
    "Asian": "Asian",
    "Black": "Black",
    "Hispanic": "Hispanic",
    "Native Amr": "Other/Multiple",
    "Hawaiian": "Other/Multiple",
    "2 or More": "Other/Multiple",
}

# Raw race labels that denote "not indicated" rather than a category → coded as
# missing (None), complete-case excluded. Distinct from an unrecognized label,
# which folds to Other/Multiple.
RACE_RAW_MISSING = frozenset({"Not Indic"})

# URM = Black + Hispanic + Native American (registered, for the confirmatory
# URM-vs-non-URM baseline contrast). Derived from the RAW race label, NOT from
# `race5`, because race5 folds Native American into "Other/Multiple" — deriving
# URM from race5 would silently lose that group. Kept as a separate stored field.
URM_RAW_RACES = frozenset({"Black", "Hispanic", "Native Amr"})

# Raw RO `Citizenship Status Descrshort` → international flag. Observed values
# {U.S. Citzn, Non Res., Perm. Res.}. REGISTERED analytic call (§4.4): only
# non-resident aliens are international; U.S. citizens AND permanent residents are
# domestic. Unrecognized / blank → None (missing).
CITIZENSHIP_INTL_RAW = frozenset({"Non Res."})
CITIZENSHIP_DOMESTIC_RAW = frozenset({"U.S. Citzn", "Perm. Res."})

# Raw RO `First Gen Undergraduate Stdnt Ind` → boolean. Observed values {Y, N,
# blank}. Y → True, N → False, blank/other → None (missing). NB: the raw value is
# a string, so it must be decoded here — never `bool("N")`, which is truthy.
FIRSTGEN_TRUE_RAW = frozenset({"Y"})
FIRSTGEN_FALSE_RAW = frozenset({"N"})

# Canonical demographic field keys carried under a participant's `demographics`.
DEMOGRAPHIC_FIELDS = ("sex", "race5", "urm", "intl", "first_gen")

# k-anonymity small-cell suppression for *published aggregate* demographic cells
# (§6). Self-adopted (IRB sets no threshold); a reported group cell with n < K is
# suppressed in output. Non-binding given the coarse single-axis groups, but
# registered. This is a disclosure rule, not an analysis floor — the additive
# ANCOVA never suppresses (its covariates borrow strength; no crossed cell is
# separately estimated).
SMALL_CELL_K = 10


def code_race(raw_race: Any) -> tuple[str | None, bool | None]:
    """Map a raw registrar race label → (`race5` bucket, `urm` flag).

    Missing (None / blank / an explicit "not indicated" sentinel) → (None, None):
    complete-case excluded per analysis. An unrecognized non-empty label folds to
    ("Other/Multiple", False) under the registered "rare → Other/Multiple" rule.
    """
    if raw_race is None or (isinstance(raw_race, str) and not raw_race.strip()):
        return None, None
    if raw_race in RACE_RAW_MISSING:
        return None, None
    race5 = RACE_RAW_TO_RACE5.get(raw_race, "Other/Multiple")
    return race5, raw_race in URM_RAW_RACES


def code_sex(raw_sex: Any) -> str | None:
    """Raw RO `Sex` code → canonical `("female"|"male")`, else None (missing)."""
    return SEX_RAW_TO_CANON.get(raw_sex)


def code_intl(raw_citizenship: Any) -> bool | None:
    """Raw RO citizenship status → `intl` bool. Non-resident → True; citizen /
    permanent resident → False; unrecognized / blank → None (missing)."""
    if raw_citizenship in CITIZENSHIP_INTL_RAW:
        return True
    if raw_citizenship in CITIZENSHIP_DOMESTIC_RAW:
        return False
    return None


def code_first_gen(raw_first_gen: Any) -> bool | None:
    """Raw RO first-gen indicator → bool. `Y` → True, `N` → False, else None."""
    if raw_first_gen in FIRSTGEN_TRUE_RAW:
        return True
    if raw_first_gen in FIRSTGEN_FALSE_RAW:
        return False
    return None


def small_cell_suppressed(n: int, *, k: int = SMALL_CELL_K) -> bool:
    """Whether an aggregate cell of size `n` must be suppressed under the k-anon
    disclosure standard (§6)."""
    return n < k


def has_demographics(inapp: dict[str, Any]) -> bool:
    """Whether the conditional registrar-demographic tiers can run: True iff the
    participants carry a `demographics` key (the join was applied). All-or-none by
    construction, so the first participant decides."""
    parts = inapp.get("participants") or []
    return bool(parts) and "demographics" in parts[0]


class ValidationError(Exception):
    """Raised when a canonical object violates its contract. Stops the run."""


# ---------------------------------------------------------------------------
# inapp-eval-1
# ---------------------------------------------------------------------------

def _check_int_in(value: Any, lo: int, hi: int, where: str) -> None:
    # bool is an int subclass in Python; a boolean is never a valid response.
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValidationError(f"{where}: expected integer in [{lo},{hi}], got {value!r}")
    if not (lo <= value <= hi):
        raise ValidationError(f"{where}: {value} out of range [{lo},{hi}]")


def validate_inapp(obj: Any) -> None:
    """Validate an `inapp-eval-1` object. Raises ValidationError on any violation.

    Treats `participants` as an unordered set — no ordering is asserted (order
    carries no analytic signal) — but `user_ref` uniqueness IS enforced, since a
    duplicate would double-count and break the Sway join.
    """
    if not isinstance(obj, dict):
        raise ValidationError("inapp: top level must be an object")
    if obj.get("schema_version") != SCHEMA_INAPP:
        raise ValidationError(
            f"inapp: schema_version must be {SCHEMA_INAPP!r}, got {obj.get('schema_version')!r}"
        )
    if not isinstance(obj.get("cohort"), str) or not obj["cohort"]:
        raise ValidationError("inapp: cohort must be a non-empty string")
    if not isinstance(obj.get("generated_at"), str) or not obj["generated_at"]:
        raise ValidationError("inapp: generated_at must be a non-empty string")
    if obj.get("source") not in INAPP_SOURCES:
        raise ValidationError(f"inapp: source must be one of {INAPP_SOURCES}, got {obj.get('source')!r}")

    participants = obj.get("participants")
    if not isinstance(participants, list):
        raise ValidationError("inapp: participants must be a list")

    # Demographics are all-or-none across the cohort (§4.4). The first participant
    # sets the expectation; each row must match so a half-joined export is rejected.
    demo_expected = bool(participants) and isinstance(participants[0], dict) \
        and "demographics" in participants[0]

    seen_refs: set[str] = set()
    for i, p in enumerate(participants):
        where = f"inapp.participants[{i}]"
        if not isinstance(p, dict):
            raise ValidationError(f"{where}: must be an object")

        ref = p.get("user_ref")
        if not isinstance(ref, str) or not ref:
            raise ValidationError(f"{where}.user_ref: must be a non-empty string")
        if ref in seen_refs:
            raise ValidationError(f"{where}.user_ref: duplicate {ref!r}")
        seen_refs.add(ref)

        if p.get("arm") not in ARMS:
            raise ValidationError(f"{where}.arm: must be one of {ARMS}, got {p.get('arm')!r}")

        started, completed = p.get("started"), p.get("completed")
        if not isinstance(started, bool):
            raise ValidationError(f"{where}.started: must be a boolean")
        if not isinstance(completed, bool):
            raise ValidationError(f"{where}.completed: must be a boolean")
        if completed and not started:
            raise ValidationError(f"{where}: completed=true requires started=true")

        responses = p.get("responses")
        if not isinstance(responses, dict):
            raise ValidationError(f"{where}.responses: must be an object")
        if set(responses.keys()) != set(INAPP_ITEMS):
            raise ValidationError(
                f"{where}.responses: keys must be exactly {sorted(INAPP_ITEMS)}, got {sorted(responses.keys())}"
            )
        peer = responses[PEER_ITEM]
        if peer is not None:
            _check_int_in(peer, PEER_MIN, PEER_MAX, f"{where}.responses.{PEER_ITEM}")
        for item in ENGAGEMENT_ITEMS:
            val = responses[item]
            if val is not None:
                _check_int_in(val, 1, 5, f"{where}.responses.{item}")

        # Optional satisfaction ("recommend", §4.2). Absent → null; when present
        # it is an integer 1-5 (or null for a non-completer / unanswered).
        sat = p.get("satisfaction")
        if sat is not None:
            _check_int_in(sat, SATISFACTION_MIN, SATISFACTION_MAX, f"{where}.satisfaction")

        # Optional administrative demographics (§4.4), conditional on release.
        if ("demographics" in p) != demo_expected:
            raise ValidationError(
                f"{where}.demographics: demographics must be present on all "
                f"participants or none (registrar join is all-or-none)"
            )
        if "demographics" in p:
            _validate_demographics(p["demographics"], f"{where}.demographics")


def _validate_demographics(demo: Any, where: str) -> None:
    """Validate a participant `demographics` dict. Every field is optional (null =
    missing / unreleased, handled complete-case per analysis); unknown keys are
    rejected so a mis-mapped registrar column is caught, not silently carried."""
    if not isinstance(demo, dict):
        raise ValidationError(f"{where}: must be an object")
    extra = set(demo.keys()) - set(DEMOGRAPHIC_FIELDS)
    if extra:
        raise ValidationError(f"{where}: unexpected keys {sorted(extra)}; allowed {list(DEMOGRAPHIC_FIELDS)}")
    if demo.get("sex") is not None and demo["sex"] not in SEX_VALUES:
        raise ValidationError(f"{where}.sex: must be one of {SEX_VALUES} or null, got {demo['sex']!r}")
    if demo.get("race5") is not None and demo["race5"] not in RACE5_VALUES:
        raise ValidationError(f"{where}.race5: must be one of {RACE5_VALUES} or null, got {demo['race5']!r}")
    for flag in ("urm", "intl", "first_gen"):
        if demo.get(flag) is not None and not isinstance(demo[flag], bool):
            raise ValidationError(f"{where}.{flag}: must be a boolean or null, got {demo.get(flag)!r}")


def finalize_inapp(
    participants: list[dict[str, Any]],
    *,
    cohort: str,
    generated_at: str,
    source: str,
) -> dict[str, Any]:
    """Assemble, de-order, and validate an `inapp-eval-1` object.

    This is the single place the anonymization ordering rule lives: participants
    are sorted by `user_ref` (post-hash) so the emitted order is a function of the
    hash only — never DB/id order. Both `inapp_exporter` and `simulate` route
    through here so the rule is enforced identically for real and simulated data.
    """
    ordered = sorted(participants, key=lambda p: p["user_ref"])
    obj = {
        "schema_version": SCHEMA_INAPP,
        "cohort": cohort,
        "generated_at": generated_at,
        "source": source,
        "participants": ordered,
    }
    validate_inapp(obj)
    return obj


# ---------------------------------------------------------------------------
# sway-return-1
# ---------------------------------------------------------------------------

def validate_sway(obj: Any) -> None:
    """Validate a `sway-return-1` object. Raises ValidationError on any violation."""
    if not isinstance(obj, dict):
        raise ValidationError("sway: top level must be an object")
    if obj.get("schema_version") != SCHEMA_SWAY:
        raise ValidationError(
            f"sway: schema_version must be {SCHEMA_SWAY!r}, got {obj.get('schema_version')!r}"
        )
    if not isinstance(obj.get("cohort"), str) or not obj["cohort"]:
        raise ValidationError("sway: cohort must be a non-empty string")
    if not isinstance(obj.get("generated_at"), str) or not obj["generated_at"]:
        raise ValidationError("sway: generated_at must be a non-empty string")

    flags = obj.get("completion_flags")
    if not isinstance(flags, list):
        raise ValidationError("sway: completion_flags must be a list")
    seen_refs: set[str] = set()
    for i, f in enumerate(flags):
        where = f"sway.completion_flags[{i}]"
        if not isinstance(f, dict):
            raise ValidationError(f"{where}: must be an object")
        ref = f.get("user_ref")
        if not isinstance(ref, str) or not ref:
            raise ValidationError(f"{where}.user_ref: must be a non-empty string")
        if ref in seen_refs:
            raise ValidationError(f"{where}.user_ref: duplicate {ref!r}")
        seen_refs.add(ref)
        if not isinstance(f.get("completed"), bool):
            raise ValidationError(f"{where}.completed: must be a boolean")

    pools = obj.get("post_sway_pools")
    if not isinstance(pools, list):
        raise ValidationError("sway: post_sway_pools must be a list")
    expected = {(arm, item) for arm in ARMS for item in ENGAGEMENT_ITEMS}
    seen: set[tuple[str, str]] = set()
    for i, pool in enumerate(pools):
        where = f"sway.post_sway_pools[{i}]"
        if not isinstance(pool, dict):
            raise ValidationError(f"{where}: must be an object")
        arm, item = pool.get("arm"), pool.get("item")
        if arm not in ARMS:
            raise ValidationError(f"{where}.arm: must be one of {ARMS}, got {arm!r} (B1/B2 must be mapped upstream)")
        if item not in ENGAGEMENT_ITEMS:
            raise ValidationError(f"{where}.item: must be one of {ENGAGEMENT_ITEMS}, got {item!r}")
        key = (arm, item)
        if key in seen:
            raise ValidationError(f"{where}: duplicate pool for {key}")
        seen.add(key)

        counts = pool.get("counts")
        if not isinstance(counts, dict):
            raise ValidationError(f"{where}.counts: must be an object")
        if set(counts.keys()) != set(LIKERT_KEYS):
            raise ValidationError(
                f"{where}.counts: keys must be exactly {list(LIKERT_KEYS)}, got {sorted(counts.keys())}"
            )
        for k in LIKERT_KEYS:
            c = counts[k]
            if isinstance(c, bool) or not isinstance(c, int) or c < 0:
                raise ValidationError(f"{where}.counts[{k}]: must be a non-negative integer, got {c!r}")

    missing = expected - seen
    if missing:
        raise ValidationError(f"sway: missing pools {sorted(missing)} (need exactly 2 arms × 2 items)")


def finalize_sway(
    *,
    cohort: str,
    generated_at: str,
    completion_flags: list[dict[str, Any]],
    post_sway_pools: list[dict[str, Any]],
) -> dict[str, Any]:
    """Assemble, de-order, and validate a `sway-return-1` object.

    The in-app analogue is `finalize_inapp`. Two invariants live here so both the
    real adapter (`sway_adapter`) and the simulator route through one place:

    - **De-ordering (FB-6):** completion flags are sorted by hashed `user_ref`, so
      the emitted order is a function of the hash only — never referral/id order.
      Combined with the shared salted hashes, unsorted order would otherwise let a
      position → identity → responses re-identification.
    - **Plaintext-ref guard (FB-7):** every flag `user_ref` must be a 64-hex digest
      (`is_hashed_ref`); a plaintext referral id here would be a de-identification
      leak, so it is a hard error rather than something the validator waves through.
    """
    for i, f in enumerate(completion_flags):
        ref = f.get("user_ref") if isinstance(f, dict) else None
        if not is_hashed_ref(ref):
            raise ValidationError(
                f"sway.completion_flags[{i}].user_ref: must be a salted 64-hex hash "
                f"(plaintext refs must be hashed on ingest), got {ref!r}"
            )
    ordered_flags = sorted(completion_flags, key=lambda f: f["user_ref"])
    obj = {
        "schema_version": SCHEMA_SWAY,
        "cohort": cohort,
        "generated_at": generated_at,
        "completion_flags": ordered_flags,
        "post_sway_pools": post_sway_pools,
    }
    validate_sway(obj)
    return obj


# ---------------------------------------------------------------------------
# Loaders
# ---------------------------------------------------------------------------

def load_inapp(path: str) -> dict[str, Any]:
    with open(path, encoding="utf-8") as fh:
        obj = json.load(fh)
    validate_inapp(obj)
    return obj


def load_sway(path: str) -> dict[str, Any]:
    with open(path, encoding="utf-8") as fh:
        obj = json.load(fh)
    validate_sway(obj)
    return obj
