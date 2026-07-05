"""Tests for the statistical primitives (Welch, Mann–Whitney, Newcombe top-box)."""

import math

import pytest
from scipy import stats

import stats_primitives as sp


# --- Welch ----------------------------------------------------------------

def test_welch_orientation_is_post_minus_pre():
    pre = [1, 1, 2, 2]
    post = [4, 4, 5, 5]
    r = sp.welch_test(pre, post)
    assert r["mean_diff"] == pytest.approx((4.5) - (1.5))  # post - pre = 3.0
    assert r["ci_low"] < r["mean_diff"] < r["ci_high"]
    assert 0.0 <= r["p"] <= 1.0
    assert r["n_pre"] == 4 and r["n_post"] == 4


def test_welch_matches_scipy():
    pre = [3, 4, 2, 5, 3, 4]
    post = [5, 4, 5, 3, 4, 5]
    r = sp.welch_test(pre, post)
    ref = stats.ttest_ind(post, pre, equal_var=False)
    assert r["t"] == pytest.approx(ref.statistic)
    assert r["p"] == pytest.approx(ref.pvalue)


def test_welch_clear_effect_is_significant():
    r = sp.welch_test([1, 1, 1, 1, 2], [5, 5, 5, 5, 4])
    assert r["p"] < 0.01
    assert r["mean_diff"] > 0


def test_welch_empty_raises():
    with pytest.raises(ValueError):
        sp.welch_test([], [1, 2, 3])


# --- Mann–Whitney ---------------------------------------------------------

def test_mann_whitney_two_sided_matches_scipy():
    pre = [1, 2, 2, 3]
    post = [3, 4, 4, 5]
    r = sp.mann_whitney(pre, post)
    # Method is pinned to asymptotic (not data-dependent 'auto') with tie/continuity.
    ref = stats.mannwhitneyu(post, pre, alternative="two-sided",
                             method="asymptotic", use_continuity=True)
    assert r["u"] == pytest.approx(ref.statistic)
    assert r["p"] == pytest.approx(ref.pvalue)


def test_mann_whitney_method_is_fixed_not_auto():
    # Tie-heavy Likert data: 'auto' resolves to asymptotic, so results match here,
    # but the pinned method must NOT silently switch to exact on tie-free small data.
    pre = [1, 2, 3, 4]
    post = [5, 6, 7, 8]  # no ties, small n -> 'auto' would pick exact
    r = sp.mann_whitney(pre, post)
    asymp = stats.mannwhitneyu(post, pre, alternative="two-sided", method="asymptotic")
    exact = stats.mannwhitneyu(post, pre, alternative="two-sided", method="exact")
    assert r["p"] == pytest.approx(asymp.pvalue)
    assert r["p"] != pytest.approx(exact.pvalue)  # confirms we did NOT use exact


# --- Newcombe top-box difference -----------------------------------------

def test_topbox_diff_orientation_and_bounds():
    # pre: 1/5 at top box; post: 4/5 at top box -> diff = +0.6
    pre = [5, 3, 3, 3, 3]
    post = [5, 5, 5, 5, 3]
    tb = sp.topbox_diff(pre, post)["top_box"]
    assert tb["prop_pre"] == pytest.approx(0.2)
    assert tb["prop_post"] == pytest.approx(0.8)
    assert tb["diff"] == pytest.approx(0.6)
    assert tb["ci_low"] < tb["diff"] < tb["ci_high"]
    assert -1.0 <= tb["ci_low"] and tb["ci_high"] <= 1.0


def test_topbox_ci_stays_in_bounds_at_ceiling():
    # Both groups near the ceiling: Wald could exceed [-1,1]; Newcombe must not.
    pre = [5] * 58 + [4] * 42       # top-box 0.58
    post = [5] * 70 + [4] * 30      # top-box 0.70
    tb = sp.topbox_diff(pre, post)["top_box"]
    assert -1.0 <= tb["ci_low"] < tb["ci_high"] <= 1.0
    assert tb["ci_low"] < tb["diff"] < tb["ci_high"]


def test_top_2_box_counts_points_4_and_5():
    pre = [3, 3, 4, 5, 2]   # top-2-box 2/5 = 0.4
    post = [4, 4, 5, 5, 1]  # top-2-box 4/5 = 0.8
    t2 = sp.topbox_diff(pre, post)["top_2_box"]
    assert t2["prop_pre"] == pytest.approx(0.4)
    assert t2["prop_post"] == pytest.approx(0.8)
    assert t2["diff"] == pytest.approx(0.4)


def test_wilson_symmetry():
    lo, hi = sp._wilson(50, 100)
    assert lo == pytest.approx(1 - hi, abs=1e-9)  # symmetric around 0.5
