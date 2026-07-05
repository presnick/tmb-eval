"""Differential-attrition check + Lee (2009) trimming bounds (pre-registration §5.5).

The TMB contrasts (H1–H3) are completers-only, symmetric across arms. That is clean
only if arm does not affect completion. We test it by comparing **completion among
starters** across arms; if arm-A starters complete at a **materially lower rate**
(the intro-placed survey items driving differential dropout), arm-A completers
become a more-selected subset and we bound the affected contrasts with **Lee (2009)
trimming bounds** rather than reading the point estimate.

**Monotonicity assumption** (stated, not proven): anyone who completes under arm A
(survey up front — the harder condition) would also complete under arm B (survey at
the end). So the higher-completion arm's completers = always-completers + marginal
completers; we trim that arm to recover the always-completer comparison.

**Bounds convention:** bounds are on the TMB effect, oriented **post(B) − pre(A)**
(matching `stats_primitives`). We trim the over-selected arm by the Lee proportion
`q = (p_hi − p_lo) / p_hi`; trimming its top tail gives the lower effect bound, its
bottom tail the upper bound.

**"Materially lower" threshold.** The pre-registration frames the trigger
qualitatively; the exact cutoff is a registered decision. `MATERIAL_COMPLETION_GAP`
(default 0.05 = 5 percentage points, arm A below arm B) is that threshold and must
be confirmed into the pre-registration before freeze. The completion rates and the
bounds are *computed and reported regardless*; the threshold only governs whether we
frame the headline within the bounds.
"""

from __future__ import annotations

from typing import Any

import numpy as np

import canonical
import comparisons

# Registered trigger: arm A completes at least this much below arm B (absolute).
# NOTE: default pending confirmation into the pre-registration (see module docstring).
MATERIAL_COMPLETION_GAP = 0.05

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
    triggered = rates["A"] < rates["B"] - MATERIAL_COMPLETION_GAP
    return {
        "rates": {arm: out[arm]["rate"] for arm in canonical.ARMS},
        "by_arm": out,
        "diff_A_minus_B": diff,
        "arm_a_lower": rates["A"] < rates["B"],
        "threshold": MATERIAL_COMPLETION_GAP,
        "triggered": triggered,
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
        trim_arm, q = "A", (rate_a - rate_b) / rate_a
        k = round(q * a.size)
        k = min(k, a.size - 1)
        high_a = float(a[k:].mean())               # drop bottom of A -> higher A -> lower effect
        low_a = float(a[: a.size - k].mean())      # drop top of A -> lower A -> higher effect
        effect_lower, effect_upper = mean_b - high_a, mean_b - low_a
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
    """Completion-by-arm check plus, when it trips, Lee bounds on each affected TMB
    contrast. Bounds are computed only when triggered (§5.5)."""
    canonical.validate_inapp(inapp)
    check = completion_by_arm(inapp)

    bounds: dict[str, Any] = {}
    if check["triggered"]:
        rate_a, rate_b = check["rates"]["A"], check["rates"]["B"]
        for spec in _AFFECTED:
            pre = comparisons.completer_values(inapp, "A", spec["item"])
            post = comparisons.completer_values(inapp, "B", spec["item"])
            bounds[spec["id"]] = lee_bounds(pre, post, rate_a, rate_b) if pre and post else None

    return {"check": check, "lee_bounds": bounds}
