"""Tests for the differential-attrition check and Lee (2009) trimming bounds."""

import pytest

import attrition
import simulate

SEED = 20260703


def _inapp(participants):
    return {"schema_version": "inapp-eval-1", "participants": participants}


def _full(participants):
    """A fully-valid `inapp-eval-1` object (validate_inapp passes)."""
    return {
        "schema_version": "inapp-eval-1", "cohort": "test",
        "generated_at": "2026-01-01T00:00:00Z", "source": "simulate",
        "participants": participants,
    }


def _p(arm, started, completed, inc=4):
    return {
        "user_ref": f"{arm}{started}{completed}{inc}",
        "arm": arm, "started": started, "completed": completed,
        "responses": {"peer_agreement": 50, "in_class_comfort": inc, "out_of_class_seeking": 3},
    }


def _many(arm, n_starters, n_completers, inc=4):
    """`n_starters` started participants for `arm`, `n_completers` of them completing;
    unique user_refs so validate_inapp accepts the object."""
    return [
        {
            "user_ref": f"{arm}-{i}",
            "arm": arm, "started": True, "completed": i < n_completers,
            "responses": {"peer_agreement": 50, "in_class_comfort": inc, "out_of_class_seeking": 3},
        }
        for i in range(n_starters)
    ]


# --- completion_by_arm ----------------------------------------------------

def test_completion_rate_among_starters():
    # Arm A: 2 starters, 1 completer -> 0.5; arm B: 2 starters, 2 completers -> 1.0.
    parts = [_p("A", True, True), _p("A", True, False),
             _p("B", True, True), _p("B", True, True)]
    c = attrition.completion_by_arm(_inapp(parts))
    assert c["rates"]["A"] == 0.5
    assert c["rates"]["B"] == 1.0
    assert c["arm_a_lower"] is True
    assert c["triggered"] is True  # gap 0.5 > threshold


def test_non_starters_excluded_from_denominator():
    parts = [_p("A", True, True), _p("A", False, False),  # non-starter ignored
             _p("B", True, True)]
    c = attrition.completion_by_arm(_inapp(parts))
    assert c["by_arm"]["A"]["n_starters"] == 1
    assert c["rates"]["A"] == 1.0


def test_small_gap_not_triggered():
    # Both arms complete at the same rate.
    parts = [_p("A", True, True), _p("A", True, False),
             _p("B", True, True), _p("B", True, False)]
    c = attrition.completion_by_arm(_inapp(parts))
    assert c["triggered"] is False
    assert c["monotonicity_violated"] is False
    assert c["status"] == "clean"


def test_boundary_gap_exactly_at_threshold_triggers():
    # A 15/20 = .75, B 16/20 = .80 → gap exactly 5 pp (A below B). The >= boundary
    # (with tolerance) means an exactly-at-threshold gap counts as material.
    c = attrition.completion_by_arm(_inapp(_many("A", 20, 15) + _many("B", 20, 16)))
    assert c["diff_A_minus_B"] == pytest.approx(-0.05)
    assert c["triggered"] is True
    assert c["status"] == "attrition_bounded"


def test_monotonicity_violated_when_b_below_a():
    # Reverse direction: A 20/20 = 1.0, B 14/20 = .70 → B materially below A.
    c = attrition.completion_by_arm(_inapp(_many("A", 20, 20) + _many("B", 20, 14)))
    assert c["monotonicity_violated"] is True
    assert c["triggered"] is False
    assert c["status"] == "monotonicity_violated"


# --- lee_bounds -----------------------------------------------------------

def test_lee_bounds_bracket_point_and_trim_higher_arm():
    pre = [3, 3, 3, 3]           # mean 3
    post = [1, 2, 3, 4, 5]       # mean 3
    b = attrition.lee_bounds(pre, post, rate_a=0.5, rate_b=1.0)
    assert b["trim_arm"] == "B"
    assert b["q"] == pytest.approx(0.5)
    assert b["k_trimmed"] == 2   # round(0.5*5) == 2
    assert b["point_effect"] == pytest.approx(0.0)
    # drop top2 of B -> [1,2,3] mean2 -> -1 ; drop bottom2 -> [3,4,5] mean4 -> +1
    assert b["effect_lower"] == pytest.approx(-1.0)
    assert b["effect_upper"] == pytest.approx(1.0)
    assert b["effect_lower"] <= b["point_effect"] <= b["effect_upper"]


def test_lee_bounds_equal_rates_collapse_to_point():
    b = attrition.lee_bounds([1, 2, 3], [2, 3, 4], rate_a=0.8, rate_b=0.8)
    assert b["trim_arm"] is None
    assert b["effect_lower"] == b["effect_upper"] == b["point_effect"]


def test_lee_bounds_reverse_direction_raises():
    # Reverse direction (arm A over-selected) violates the registered monotonicity.
    # FB-3 deleted the trim-A path — lee_bounds refuses to bound rather than pick the
    # direction from the data.
    with pytest.raises(ValueError):
        attrition.lee_bounds([1, 2, 3, 4, 5], [3, 3, 3], rate_a=1.0, rate_b=0.5)


def test_lee_bounds_empty_raises():
    with pytest.raises(ValueError):
        attrition.lee_bounds([], [1, 2], 0.5, 1.0)


# --- run_attrition on fixtures --------------------------------------------

def test_symmetric_completion_scenario_passes():
    inapp, _ = simulate.simulate("null", seed=SEED)
    r = attrition.run_attrition(inapp)
    assert r["check"]["triggered"] is False
    assert r["lee_bounds"] == {}   # no bounds when not triggered


def test_differential_attrition_scenario_trips_and_bounds_all_tmb():
    inapp, _ = simulate.simulate("differential_attrition", seed=SEED)
    r = attrition.run_attrition(inapp)
    assert r["check"]["triggered"] is True
    assert r["monotonicity_violated"] is False
    assert set(r["lee_bounds"]) == {"h1-agreement", "h2-comfort", "h3-seeking"}
    for b in r["lee_bounds"].values():
        assert b["trim_arm"] == "B"  # arm B over-selected (A dropped out more)
        assert b["effect_lower"] <= b["point_effect"] <= b["effect_upper"]


def test_run_attrition_reverse_direction_flags_and_skips_bounds():
    # Arm B materially below arm A → monotonicity violated: no bounds, flag set (FB-3).
    inapp = _full(_many("A", 20, 20) + _many("B", 20, 14))
    r = attrition.run_attrition(inapp)
    assert r["monotonicity_violated"] is True
    assert r["check"]["triggered"] is False
    assert r["lee_bounds"] == {}  # deliberately not bounded in the reverse direction
