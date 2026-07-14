"""Comparison tests: H1 no-floor + sensitivity, H2/H3 ceiling branch, run against
both hand-built inputs (deterministic branch coverage) and scenario fixtures."""

import pytest

import comparisons as C
import decision_rule as dr
import simulate

SEED = 20260703


# --- compare_engagement branches (hand-built, deterministic) --------------

def test_engagement_ok_branch_reports_tests():
    pre = [3] * 90 + [5] * 10        # top-box 0.10 -> ok
    post = [3] * 60 + [4] * 20 + [5] * 20
    r = C.compare_engagement(pre, post, hid="h2-comfort", hypothesis="H2",
                             item="in_class_comfort", contrast="tmb")
    assert r["flag"] == dr.OK
    assert r["welch"] is not None
    assert r["mann_whitney"] is not None
    assert r["top_box_diff"]["top_box"]["diff"] > 0
    assert set(r["distributions"]["pre"].keys()) == {"1", "2", "3", "4", "5"}


def test_robustness_confirmatory_when_both_significant():
    # Large clear upward shift → both Welch and M–W significant → confirmatory.
    r = C.compare_engagement([2] * 40, [4] * 40, hid="h2-comfort", hypothesis="H2",
                             item="in_class_comfort", contrast="tmb")
    assert r["robustness"] == "confirmatory"
    assert r["direction_supported"] is True
    assert r["observed_direction"] == "increase"


def test_robustness_not_significant_when_no_effect():
    r = C.compare_engagement([3] * 40, [3] * 39 + [4], hid="h2-comfort", hypothesis="H2",
                             item="in_class_comfort", contrast="tmb")
    assert r["robustness"] == "not_significant"


def test_direction_flagged_when_significant_effect_opposes_prediction():
    # Predicted increase, but post is clearly LOWER → significant wrong-direction.
    r = C.compare_engagement([4] * 40, [2] * 40, hid="h2-comfort", hypothesis="H2",
                             item="in_class_comfort", contrast="tmb",
                             predicted_direction="increase")
    assert r["observed_direction"] == "decrease"
    assert r["direction_supported"] is False


def test_robustness_matches_pvalues_property():
    # Whatever the data, the label must be consistent with the two p-values.
    r = C.compare_engagement([1, 2, 3, 4, 5] * 6, [2, 3, 3, 4, 5] * 6, hid="h2-comfort",
                             hypothesis="H2", item="in_class_comfort", contrast="tmb")
    wp, mp = r["welch"]["p"], r["mann_whitney"]["p"]
    expected = ("not_significant" if wp >= dr.ALPHA
                else "scaling_sensitive" if mp >= dr.ALPHA else "confirmatory")
    assert r["robustness"] == expected


def test_engagement_ceiling_branch_suppresses_tests():
    pre = [5] * 70 + [4] * 30        # top-box 0.70 -> ceiling
    post = [5] * 80 + [4] * 20
    r = C.compare_engagement(pre, post, hid="h3-seeking", hypothesis="H3",
                             item="out_of_class_seeking", contrast="tmb")
    assert r["flag"] == dr.CEILING
    assert r["welch"] is None
    assert r["mann_whitney"] is None
    # Descriptive top-box CI is still reported.
    assert r["top_box_diff"]["top_box"]["diff"] == pytest.approx(0.10)
    assert "ceiling_note" in r


def test_engagement_boundary_exactly_060_is_ceiling():
    pre = [5] * 60 + [4] * 40        # top-box exactly 0.60
    post = [5] * 65 + [4] * 35
    r = C.compare_engagement(pre, post, hid="h3-seeking", hypothesis="H3",
                             item="out_of_class_seeking", contrast="tmb")
    assert r["flag"] == dr.CEILING


# --- extraction -----------------------------------------------------------

def test_completer_values_excludes_noncompleters():
    inapp = {
        "participants": [
            {"arm": "A", "completed": True, "responses": {"in_class_comfort": 4, "peer_agreement": 1, "out_of_class_seeking": 3}},
            {"arm": "A", "completed": False, "responses": {"in_class_comfort": 5, "peer_agreement": 1, "out_of_class_seeking": 3}},
            {"arm": "A", "completed": True, "responses": {"in_class_comfort": None, "peer_agreement": 1, "out_of_class_seeking": 3}},
        ]
    }
    assert C.completer_values(inapp, "A", "in_class_comfort") == [4]  # non-completer + null dropped


# --- H1 on fixtures -------------------------------------------------------

def test_h1_always_reports_and_has_sensitivity():
    inapp, _ = simulate.simulate("null", seed=SEED)
    r = C.compare_h1(inapp)
    assert r["flag"] == dr.OK
    assert r["welch"] is not None
    s = r["sensitivity_exclude_zero"]
    assert s["welch"] is not None
    assert 0.0 <= s["exact_zero_rate_pre"] <= 1.0


def test_h1_realistic_shows_decrease():
    inapp, _ = simulate.simulate("realistic", seed=SEED)
    r = C.compare_h1(inapp)
    # H1 predicts a decrease: arm B (post) mean below arm A (pre).
    assert r["welch"]["mean_diff"] < 0


def test_h1_boundary_exercises_exact_zero_sensitivity():
    inapp, _ = simulate.simulate("boundary", seed=SEED)
    r = C.compare_h1(inapp)
    s = r["sensitivity_exclude_zero"]
    assert s["n_excluded_pre"] > 0 and s["n_excluded_post"] > 0
    assert s["exact_zero_rate_pre"] > 0.1  # scenario injects ~0.20
    assert s["welch"] is not None


# --- H2/H3 on fixtures ----------------------------------------------------

def test_run_tmb_returns_all_three():
    inapp, _ = simulate.simulate("realistic", seed=SEED)
    results = C.run_tmb(inapp)
    assert set(results) == {"h1-agreement", "h2-comfort", "h3-seeking"}


def test_realistic_engagement_ok_and_positive():
    inapp, _ = simulate.simulate("realistic", seed=SEED)
    results = C.run_tmb(inapp)
    for hid in ("h2-comfort", "h3-seeking"):
        r = results[hid]
        assert r["flag"] == dr.OK
        assert r["welch"]["mean_diff"] > 0        # predicted increase
        assert r["mann_whitney"] is not None


def test_ceiling_scenario_fires_on_seeking_only():
    inapp, _ = simulate.simulate("ceiling", seed=SEED)
    results = C.run_tmb(inapp)
    assert results["h3-seeking"]["flag"] == dr.CEILING
    assert results["h3-seeking"]["welch"] is None
    assert results["h2-comfort"]["flag"] == dr.OK
    assert results["h2-comfort"]["welch"] is not None
