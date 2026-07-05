"""Statistical primitives for the confirmatory comparisons (pre-registration §5.1).

Kept separate and thin so every reported number traces to one documented
computation (auditability constraint):

- `welch_test`      — two-sample Welch t-test + mean difference + 95% CI (item of
                      record for all hypotheses).
- `mann_whitney`    — two-sided Mann–Whitney U (ordinal robustness check, engagement
                      items).
- `topbox_diff`     — difference in top-box / top-2-box proportions with a 95% CI
                      (descriptive effect-location; NO significance claim).

**Difference convention:** every difference is **post − pre** = group *b* minus
group *a* (for TMB contrasts, arm B minus arm A). H1 predicts this is negative
(a decrease); H2–H5 predict positive. No sign-flipping — direction is interpreted
in the report layer (§5.2).

**Top-box CI method:** Newcombe's score-based interval for the difference of two
independent proportions (Newcombe 1998, method 10), built from Wilson score
intervals. Chosen over the Wald interval because top-box proportions can sit near
1.0 on the ceiling items, where Wald coverage degrades and can exceed [−1, 1];
Newcombe stays in-bounds and keeps nominal coverage near the boundary. Deterministic.
"""

from __future__ import annotations

import math
from typing import Sequence

import numpy as np
from scipy import stats

# z for a two-sided 95% interval.
_Z_95 = 1.959963984540054


def _as_array(values: Sequence[float], name: str) -> np.ndarray:
    arr = np.asarray(list(values), dtype=float)
    if arr.size == 0:
        raise ValueError(f"{name}: empty group")
    return arr


def welch_test(pre: Sequence[float], post: Sequence[float], *, confidence: float = 0.95) -> dict:
    """Two-sample Welch t-test on `post` vs `pre`. The difference and its CI are
    oriented as **post − pre** (scipy is called as `ttest_ind(post, pre)`)."""
    a = _as_array(pre, "pre")
    b = _as_array(post, "post")
    res = stats.ttest_ind(b, a, equal_var=False)
    ci = res.confidence_interval(confidence)
    return {
        "n_pre": int(a.size),
        "n_post": int(b.size),
        "mean_pre": float(a.mean()),
        "mean_post": float(b.mean()),
        "sd_pre": float(a.std(ddof=1)) if a.size > 1 else float("nan"),
        "sd_post": float(b.std(ddof=1)) if b.size > 1 else float("nan"),
        "mean_diff": float(b.mean() - a.mean()),  # post - pre
        "ci_low": float(ci.low),
        "ci_high": float(ci.high),
        "t": float(res.statistic),
        "p": float(res.pvalue),
        "df": float(res.df),
    }


def mann_whitney(pre: Sequence[float], post: Sequence[float]) -> dict:
    """Two-sided Mann–Whitney U on `post` vs `pre` (ranks only). The p-value is
    symmetric in the argument order; `u` is the statistic for `post`.

    Method is pinned to the **asymptotic** normal approximation (fixed in advance,
    not chosen from the realized data via `method="auto"`) with tie and continuity
    corrections — the tie correction is essential for the heavy ties in 5-point
    Likert data (pre-registration §5.1)."""
    a = _as_array(pre, "pre")
    b = _as_array(post, "post")
    res = stats.mannwhitneyu(b, a, alternative="two-sided", method="asymptotic", use_continuity=True)
    return {"u": float(res.statistic), "p": float(res.pvalue)}


def _wilson(x: int, n: int) -> tuple[float, float]:
    """Wilson score interval (low, high) for a proportion x/n."""
    if n == 0:
        raise ValueError("_wilson: n=0")
    z = _Z_95
    phat = x / n
    denom = 1 + z * z / n
    center = (phat + z * z / (2 * n)) / denom
    half = (z * math.sqrt(phat * (1 - phat) / n + z * z / (4 * n * n))) / denom
    return center - half, center + half


def _newcombe_diff(x1: int, n1: int, x2: int, n2: int) -> tuple[float, float]:
    """Newcombe method-10 CI for p1 − p2, from the two Wilson intervals."""
    p1, p2 = x1 / n1, x2 / n2
    l1, u1 = _wilson(x1, n1)
    l2, u2 = _wilson(x2, n2)
    diff = p1 - p2
    lower = diff - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2)
    upper = diff + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)
    return lower, upper


def _prop_diff(pre: np.ndarray, post: np.ndarray, wanted: set[int]) -> dict:
    n_pre, n_post = int(pre.size), int(post.size)
    x_pre = int(sum(1 for v in pre if int(v) in wanted))
    x_post = int(sum(1 for v in post if int(v) in wanted))
    p_pre, p_post = x_pre / n_pre, x_post / n_post
    lo, hi = _newcombe_diff(x_post, n_post, x_pre, n_pre)  # post - pre
    return {
        "prop_pre": p_pre,
        "prop_post": p_post,
        "diff": p_post - p_pre,  # post - pre
        "ci_low": lo,
        "ci_high": hi,
    }


def topbox_diff(
    pre: Sequence[int],
    post: Sequence[int],
    *,
    top_point: int = 5,
    top2_points: tuple[int, int] = (4, 5),
) -> dict:
    """Top-box and top-2-box proportion differences (post − pre), each with a 95%
    Newcombe CI. Descriptive only — no significance claim (§5.1)."""
    a = _as_array(pre, "pre")
    b = _as_array(post, "post")
    return {
        "top_box": _prop_diff(a, b, {top_point}),
        "top_2_box": _prop_diff(a, b, set(top2_points)),
    }
