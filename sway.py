"""Sway marginal effect (H4, H5) — pre-registration §5.4.

Consumes the canonical `sway-return-1` object (from `sway_adapter`) plus the
canonical `inapp-eval-1` object, and produces the two Sway-marginal contrasts:

- **Baseline (pre-Sway):** the *post-module* in-app answers of **arm-B**
  Sway-completers, identified by joining `inapp` rows to Sway's `completion_flags`
  on `user_ref`. Individual-level (we own it), so the ceiling rule and all stats
  apply directly.
- **Post-Sway:** completers' post-Sway responses reconstructed from the returned
  per-arm count pools, **pooled across arms A/B** — conditional on a per-item
  **arm-invariance check**. Pre-registered gate: pool unless the check detects an
  arm difference (**p < 0.10 OR arm gap > 0.1 SD**); otherwise fall back to the
  **arm-B pool only**. The thresholds are deliberately lax toward flagging a
  difference (the convenient answer here is the null), and arm B is the correct
  headline baseline regardless — pooling arm A in is a precision bonus taken only
  when exchangeability looks clean.
- **Test:** unpaired comparison of the pooled post-Sway estimate against the arm-B
  post-module baseline, per item — via the same `compare_engagement` machinery as
  H2/H3 (Welch + M–W + top-box CI, with the ceiling rule on the baseline).

The registered-MDE / "inconclusive, not null" reporting for small completer n is a
report-layer concern (Batch 4); this module supplies the realized ns it needs.
"""

from __future__ import annotations

import math
from typing import Any

import numpy as np
from scipy import stats

import canonical
import comparisons
import decision_rule

# α and magnitude gate for the arm-invariance check (§5.4).
INVARIANCE_ALPHA = 0.10
INVARIANCE_GAP_SD = 0.10

SWAY_HYPOTHESES = (
    {"id": "h4-comfort-sway", "hypothesis": "H4", "item": "in_class_comfort"},
    {"id": "h5-seeking-sway", "hypothesis": "H5", "item": "out_of_class_seeking"},
)

POOL = "pool"
ARM_B_ONLY = "arm-b-only"


# ---------------------------------------------------------------------------
# Pool helpers
# ---------------------------------------------------------------------------

def _pool_counts(sway: dict[str, Any], arm: str, item: str) -> dict[str, int]:
    for pool in sway["post_sway_pools"]:
        if pool["arm"] == arm and pool["item"] == item:
            return pool["counts"]
    raise KeyError(f"no post-Sway pool for arm={arm} item={item}")


def expand_counts(counts: dict[str, int]) -> list[int]:
    """Reconstruct an individual-response list from a Likert count distribution."""
    out: list[int] = []
    for k in canonical.LIKERT_KEYS:
        out.extend([int(k)] * counts[k])
    return out


def _sway_completer_refs(sway: dict[str, Any]) -> set[str]:
    return {f["user_ref"] for f in sway["completion_flags"] if f["completed"]}


# Tolerance for incidental completer/pool discrepancies before the integrity check
# flags a probable export/join error (pre-registration §5.6; PRE-REG-UPDATES #4).
# The allowed slack is max(0.5%, 1 record): the fraction tightens the old ≤1%, and the
# absolute 1-record floor keeps a benign off-by-one on a *small* pool (low Sway uptake)
# from tripping the gate.
INTEGRITY_TOLERANCE = 0.005      # 0.5%
INTEGRITY_ABS_FLOOR = 1          # at least 1 record of slack, always


def pool_integrity_check(inapp: dict[str, Any], sway: dict[str, Any]) -> dict[str, Any]:
    """Verify the completion ⇔ pool-inclusion contract (§5.4 / §5.6).

    Under Sway's forced-response post-survey, a user is flagged `completed` iff their
    responses are in the returned pool. So per arm: (completer count) must equal
    (pool n) for each item, and both items' pool n's must match. Arm isn't in the
    flags — we map each completer's `user_ref` to its arm from our own in-app
    records. Any discrepancy beyond a small tolerance is a probable export/join
    error, not benign nonresponse.
    """
    arm_by_ref = {p["user_ref"]: p["arm"] for p in inapp["participants"]}
    completers_by_arm = {arm: 0 for arm in canonical.ARMS}
    unknown = 0
    for ref in _sway_completer_refs(sway):
        arm = arm_by_ref.get(ref)
        if arm in completers_by_arm:
            completers_by_arm[arm] += 1
        else:
            unknown += 1

    def _off(a: int, b: int) -> bool:
        # Material iff the gap exceeds BOTH the fractional and the absolute-floor slack.
        return abs(a - b) > max(INTEGRITY_ABS_FLOOR, INTEGRITY_TOLERANCE * max(a, b))

    per_arm: dict[str, Any] = {}
    mismatches: list[str] = []
    for arm in canonical.ARMS:
        n_comp = completers_by_arm[arm]
        pool_n = {item: sum(_pool_counts(sway, arm, item).values()) for item in canonical.ENGAGEMENT_ITEMS}
        per_arm[arm] = {"n_completers": n_comp, "pool_n": pool_n}
        for item, n in pool_n.items():
            if _off(n, n_comp):
                mismatches.append(f"arm {arm} {item}: pool n={n} vs {n_comp} completers")
        ns = list(pool_n.values())
        if _off(ns[0], ns[1]):
            mismatches.append(f"arm {arm}: item pool n's differ {pool_n} (both items are forced-response)")
    if unknown:
        mismatches.append(f"{unknown} completer flag(s) have no matching in-app arm (join/hashing error)")

    return {
        "ok": not mismatches,
        "completers_by_arm": completers_by_arm,
        "unknown_refs": unknown,
        "per_arm": per_arm,
        "mismatches": mismatches,
        "tolerance": INTEGRITY_TOLERANCE,
        "abs_floor": INTEGRITY_ABS_FLOOR,
    }


def sway_baseline_values(inapp: dict[str, Any], sway: dict[str, Any], item: str) -> list[int]:
    """Arm-B Sway-completers' post-module in-app responses for `item`.

    Join: arm B, module-completer, and user_ref ∈ Sway completers (completion
    flag). Non-null only.
    """
    refs = _sway_completer_refs(sway)
    return [
        p["responses"][item]
        for p in inapp["participants"]
        if p["arm"] == "B"
        and p["completed"]
        and p["user_ref"] in refs
        and p["responses"][item] is not None
    ]


def sway_baseline_integrity(inapp: dict[str, Any], sway: dict[str, Any]) -> dict[str, Any]:
    """Tripwire for the Sway-baseline join (FB-4 sibling to `inapp_integrity_check`).

    The Sway baseline is arm-B module-completers who are also Sway-completers; their
    in-app engagement items are forced-response, so a NULL among them is structurally
    impossible — a probable join/extraction bug, not nonresponse. `sway_baseline_values`
    silently drops such NULLs; this counts non-null vs eligible per item so the drop is
    never silent."""
    refs = _sway_completer_refs(sway)
    eligible = [
        p for p in inapp["participants"]
        if p["arm"] == "B" and p["completed"] and p["user_ref"] in refs
    ]
    n = len(eligible)
    per_item: dict[str, Any] = {}
    shortfalls: list[str] = []
    for item in canonical.ENGAGEMENT_ITEMS:
        n_nonnull = sum(1 for p in eligible if p["responses"][item] is not None)
        per_item[item] = {"n_eligible": n, "n_nonnull": n_nonnull, "n_missing": n - n_nonnull}
        if n_nonnull < n:
            shortfalls.append(
                f"sway baseline {item}: {n - n_nonnull} of {n} completers missing "
                f"(forced-response — probable join/extraction bug)"
            )
    return {"ok": not shortfalls, "n_eligible": n, "per_item": per_item, "shortfalls": shortfalls}


# ---------------------------------------------------------------------------
# Arm-invariance check + pooling gate
# ---------------------------------------------------------------------------

def arm_invariance_check(sway: dict[str, Any], item: str) -> dict[str, Any]:
    """Compare the arm-A vs arm-B post-Sway pools for one item and decide whether
    to pool. Returns the decision plus the stats behind it.

    Pool unless (Welch p < 0.10) OR (|mean gap| / pooled SD > 0.1). If a pool is
    empty we cannot run the check and fall back to arm-B-only.
    """
    a = expand_counts(_pool_counts(sway, "A", item))
    b = expand_counts(_pool_counts(sway, "B", item))
    n_a, n_b = len(a), len(b)

    result: dict[str, Any] = {
        "item": item,
        "n_A": n_a,
        "n_B": n_b,
        "mean_A": float(np.mean(a)) if n_a else float("nan"),
        "mean_B": float(np.mean(b)) if n_b else float("nan"),
    }

    if n_a == 0 or n_b == 0:
        result.update(
            p=float("nan"), gap_in_sd=float("nan"),
            decision=ARM_B_ONLY,
            triggered_by=["empty-pool"],
            note="An arm pool was empty; cannot assess invariance — fall back to arm-B-only.",
        )
        return result

    arr_a, arr_b = np.asarray(a, float), np.asarray(b, float)
    welch = stats.ttest_ind(arr_a, arr_b, equal_var=False)
    # Pooled SD (classic two-sample), guarding the degenerate zero-variance case.
    if n_a + n_b > 2:
        pooled_var = (
            (n_a - 1) * arr_a.var(ddof=1) + (n_b - 1) * arr_b.var(ddof=1)
        ) / (n_a + n_b - 2)
    else:
        pooled_var = 0.0
    pooled_sd = math.sqrt(pooled_var)
    gap = abs(arr_a.mean() - arr_b.mean())
    gap_in_sd = gap / pooled_sd if pooled_sd > 0 else (0.0 if gap == 0 else float("inf"))

    triggered = []
    if welch.pvalue < INVARIANCE_ALPHA:
        triggered.append(f"p<{INVARIANCE_ALPHA}")
    if gap_in_sd > INVARIANCE_GAP_SD:
        triggered.append(f"gap>{INVARIANCE_GAP_SD}SD")

    result.update(
        p=float(welch.pvalue),
        gap_in_sd=float(gap_in_sd),
        pooled_sd=float(pooled_sd),
        decision=ARM_B_ONLY if triggered else POOL,
        triggered_by=triggered,
    )
    return result


def post_sway_values(sway: dict[str, Any], item: str, decision: str) -> list[int]:
    """Reconstruct the post-Sway response list per the pooling decision."""
    b = expand_counts(_pool_counts(sway, "B", item))
    if decision == ARM_B_ONLY:
        return b
    return expand_counts(_pool_counts(sway, "A", item)) + b


# ---------------------------------------------------------------------------
# H4 / H5
# ---------------------------------------------------------------------------

def compare_sway(inapp: dict[str, Any], sway: dict[str, Any], spec: dict[str, str]) -> dict[str, Any]:
    item = spec["item"]
    baseline = sway_baseline_values(inapp, sway, item)
    invariance = arm_invariance_check(sway, item)
    post = post_sway_values(sway, item, invariance["decision"])

    result = comparisons.compare_engagement(
        baseline, post,
        hid=spec["id"], hypothesis=spec["hypothesis"], item=item,
        contrast="sway-marginal", predicted_direction="increase",
    )

    # (The completion ⇔ pool-inclusion contract is verified once per run by
    # pool_integrity_check, surfaced at the pipeline/report level, not per hypothesis.)
    result["sway"] = {
        "arm_invariance": invariance,
        "pooling_decision": invariance["decision"],
        "baseline_n": len(baseline),
        "post_n": len(post),
        "n_sway_completers": len(_sway_completer_refs(sway)),
        "pools_used": ["A", "B"] if invariance["decision"] == POOL else ["B"],
    }
    return result


def run_sway(inapp: dict[str, Any], sway: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Run H4–H5 against validated canonical objects. Returns {id: result}.

    Mechanized pool-integrity gate (§5.6): a **material** discrepancy in the
    completion ⇔ pool-inclusion contract impugns the whole Sway return, so on failure
    we suppress the inferential outputs for **all** H4/H5 (null `welch`/`mann_whitney`,
    `integrity_failed=True`), mirroring the ceiling branch — descriptive distributions
    still render. The default is all-of-Sway, not per-contrast."""
    canonical.validate_inapp(inapp)
    canonical.validate_sway(sway)
    integrity = pool_integrity_check(inapp, sway)
    results = {spec["id"]: compare_sway(inapp, sway, spec) for spec in SWAY_HYPOTHESES}
    for r in results.values():
        r["integrity_failed"] = not integrity["ok"]
        if not integrity["ok"]:
            # Suppress inference until the discrepancy is resolved; keep descriptives.
            r["welch"] = None
            r["mann_whitney"] = None
            r.pop("robustness", None)
            r.pop("observed_direction", None)
            r.pop("direction_supported", None)
    return results
