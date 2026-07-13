"""Differential-attrition check + Lee (2009) trimming bounds (pre-registration §5.5).

The TMB contrasts (H1–H3) are completers-only, symmetric across arms. That is clean
only if arm does not affect completion. We test it by comparing **completion among
starters** across arms and respond directionally (FB-3):

- **Arm A materially below arm B** (the expected direction — the intro-placed survey
  items drive differential dropout, consistent with the registered monotonicity):
  arm-A completers are a more-selected subset, so we bound the affected contrasts with
  **Lee (2009) trimming bounds** on the over-selected arm B rather than reading the
  point estimate.
- **Arm B materially below arm A** (the reverse — it *violates* the registered
  monotonicity): we do **not** bound. Picking the monotonicity direction from the data
  would itself be a researcher degree of freedom, and Lee bounds are valid only under
  the registered direction. Instead we surface a `monotonicity_violated` status, report
  the differential, flag the affected contrasts as not-cleanly-identified, and caveat
  the point estimates pending investigation for a data/pipeline error.

**Monotonicity assumption** (stated, not proven): anyone who completes under arm A
(survey up front — the harder condition) would also complete under arm B (survey at
the end). So under the expected direction arm B's completers = always-completers +
marginal completers; we trim arm B to recover the always-completer comparison.

**Bounds convention:** bounds are on the TMB effect, oriented **post(B) − pre(A)**
(matching `stats_primitives`). We trim the over-selected arm B by the Lee proportion
`q = (rate_B − rate_A) / rate_B`; trimming its top tail gives the lower effect bound,
its bottom tail the upper bound.

**"Materially lower" threshold.** `MATERIAL_COMPLETION_GAP` (0.05 = 5 percentage
points) is the registered trigger (PRE-REGISTRATION.md §5.5; PRE-REG-UPDATES #2). The
completion **rates** are computed and reported regardless of the gap; the **bounds**
are computed only when the gap is material and in the expected (arm-A-lower) direction.
"""

from __future__ import annotations

from typing import Any

import numpy as np

import canonical
import comparisons

# Registered trigger: arm A completes at least this much below arm B (absolute).
# Registered at 5 pp (PRE-REGISTRATION.md §5.5; PRE-REG-UPDATES #2).
MATERIAL_COMPLETION_GAP = 0.05

# Float tolerance so an exactly-at-threshold gap counts as material (>= not >).
_GAP_TOL = 1e-9

# The TMB contrasts Lee bounds can apply to (H1–H3). H4/H5 are Sway completer-only.
_AFFECTED = (
    {"id": "h1-agreement", "item": canonical.PEER_ITEM},
    {"id": "h2-comfort", "item": "in_class_comfort"},
    {"id": "h3-seeking", "item": "out_of_class_seeking"},
)


def completion_by_arm(inapp: dict[str, Any]) -> dict[str, Any]:
    """Completion rate among *starters*, per arm. Non-starters are irrelevant."""
    out: dict[str, Any] = {}
    rates: dict[str, float] = {}
    for arm in canonical.ARMS:
        starters = [p for p in inapp["participants"] if p["arm"] == arm and p["started"]]
        completers = [p for p in starters if p["completed"]]
        n_s, n_c = len(starters), len(completers)
        rate = n_c / n_s if n_s else float("nan")
        rates[arm] = rate
        out[arm] = {"n_starters": n_s, "n_completers": n_c, "rate": rate}

    diff = rates["A"] - rates["B"]  # arm A minus arm B; negative = A lower
    # Symmetric detection: a material gap (>= threshold) in *either* direction.
    a_below_b = (rates["B"] - rates["A"]) >= MATERIAL_COMPLETION_GAP - _GAP_TOL
    b_below_a = (rates["A"] - rates["B"]) >= MATERIAL_COMPLETION_GAP - _GAP_TOL
    if a_below_b:
        status = "attrition_bounded"      # expected direction → Lee bounds (trim B)
    elif b_below_a:
        status = "monotonicity_violated"  # reverse → do NOT bound; flag + investigate
    else:
        status = "clean"
    return {
        "rates": {arm: out[arm]["rate"] for arm in canonical.ARMS},
        "by_arm": out,
        "diff_A_minus_B": diff,
        "arm_a_lower": rates["A"] < rates["B"],
        "threshold": MATERIAL_COMPLETION_GAP,
        "status": status,
        "triggered": a_below_b,            # True only in the boundable (A-lower) direction
        "monotonicity_violated": b_below_a,
    }


def lee_bounds(
    arm_a_vals: list[float],
    arm_b_vals: list[float],
    rate_a: float,
    rate_b: float,
) -> dict[str, Any]:
    """Lee (2009) bounds on the effect **mean_B − mean_A**, trimming the
    over-selected (higher-completion) arm. Collapses to the point estimate when the
    completion rates are equal."""
    a = np.sort(np.asarray(arm_a_vals, dtype=float))
    b = np.sort(np.asarray(arm_b_vals, dtype=float))
    if a.size == 0 or b.size == 0:
        raise ValueError("lee_bounds: empty group")
    mean_a, mean_b = float(a.mean()), float(b.mean())
    point = mean_b - mean_a

    if rate_b > rate_a:
        trim_arm, q = "B", (rate_b - rate_a) / rate_b
        k = round(q * b.size)
        k = min(k, b.size - 1)  # never trim the whole group
        low_mean = float(b[: b.size - k].mean())   # drop top of B -> lower effect
        high_mean = float(b[k:].mean())            # drop bottom of B -> higher effect
        effect_lower, effect_upper = low_mean - mean_a, high_mean - mean_a
    elif rate_a > rate_b:
        # Reverse direction (arm A over-selected) violates the registered
        # monotonicity. We deliberately do not bound here — run_attrition detects
        # this as `monotonicity_violated` and never calls lee_bounds for it. Guard
        # against misuse (choosing the direction from data would be a hidden DOF).
        raise ValueError(
            "lee_bounds: rate_A > rate_B violates the registered monotonicity "
            "direction; do not bound (see run_attrition monotonicity_violated)"
        )
    else:
        trim_arm, q, k = None, 0.0, 0
        effect_lower = effect_upper = point

    return {
        "trim_arm": trim_arm,
        "q": q,
        "k_trimmed": k,
        "point_effect": point,
        "effect_lower": effect_lower,
        "effect_upper": effect_upper,
        "mean_A": mean_a,
        "mean_B": mean_b,
    }


def run_attrition(inapp: dict[str, Any]) -> dict[str, Any]:
    """Completion-by-arm check plus a directional response (FB-3, §5.5):

    - expected direction (arm A materially below arm B) → Lee bounds on each affected
      TMB contrast (trimming the over-selected arm B);
    - reverse direction (arm B materially below arm A) → NO bounds; the returned
      `monotonicity_violated` flag marks the affected contrasts as not-cleanly-identified
      and signals investigation for a data/pipeline error;
    - no material gap → point estimates read cleanly, no bounds.
    """
    canonical.validate_inapp(inapp)
    check = completion_by_arm(inapp)

    bounds: dict[str, Any] = {}
    if check["triggered"]:  # material gap in the expected (arm-A-lower) direction only
        rate_a, rate_b = check["rates"]["A"], check["rates"]["B"]
        for spec in _AFFECTED:
            pre = comparisons.completer_values(inapp, "A", spec["item"])
            post = comparisons.completer_values(inapp, "B", spec["item"])
            bounds[spec["id"]] = lee_bounds(pre, post, rate_a, rate_b) if pre and post else None

    return {
        "check": check,
        "lee_bounds": bounds,
        "monotonicity_violated": check["monotonicity_violated"],
    }
