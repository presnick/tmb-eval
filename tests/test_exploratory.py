"""Tests for the exploratory gender-moderation analysis (§5.7, non-confirmatory)."""

import pytest

import itertools

import exploratory
import simulate

SEED = 20260703
_counter = itertools.count()


def _p(arm, completed, gender, inc):
    return {
        "user_ref": f"u{next(_counter)}",
        "arm": arm, "started": True, "completed": completed,
        "gender_proxy": gender,
        "responses": {"peer_agreement": 50, "in_class_comfort": inc, "out_of_class_seeking": 3},
    }


def _cohort(spec):
    """spec: list of (arm, completed, gender, in_class_value, count)."""
    parts = []
    for arm, completed, gender, val, count in spec:
        parts.extend(_p(arm, completed, gender, val) for _ in range(count))
    return {
        "schema_version": "inapp-eval-1", "cohort": "2026",
        "generated_at": "2026-09-15T12:00:00Z", "source": "simulate",
        "participants": parts,
    }


# --- coverage -------------------------------------------------------------

def test_coverage_counts_and_rates():
    inapp = _cohort([
        ("A", True, "F", 3, 10), ("A", True, "M", 3, 6), ("A", True, "unknown", 3, 4),
    ])
    cov = exploratory.run(inapp)["coverage"]
    assert cov["n_completers"] == 20
    assert cov["counts"] == {"F": 10, "M": 6, "unknown": 4}
    assert cov["classified_rate"] == pytest.approx(0.8)
    assert cov["unknown_rate"] == pytest.approx(0.2)


def test_noncompleters_excluded_from_coverage():
    inapp = _cohort([("A", True, "F", 3, 5), ("A", False, "F", 3, 3)])
    assert exploratory.run(inapp)["coverage"]["n_completers"] == 5


# --- moderation -----------------------------------------------------------

def test_interaction_detected_when_effect_differs_by_gender():
    # F: big A->B lift (mean ~2.5 -> ~4.5, effect +2); M: none (~3.5 -> ~3.5).
    # Groups carry within-stratum variance so the SE is real. Interaction ~ +2.
    inapp = _cohort([
        ("A", True, "F", 2, 40), ("A", True, "F", 3, 40), ("B", True, "F", 4, 40), ("B", True, "F", 5, 40),
        ("A", True, "M", 3, 40), ("A", True, "M", 4, 40), ("B", True, "M", 3, 40), ("B", True, "M", 4, 40),
    ])
    r = exploratory.run(inapp)["by_hypothesis"]["h2-comfort"]
    assert r["strata"]["F"]["effect"] == pytest.approx(2.0)
    assert r["strata"]["M"]["effect"] == pytest.approx(0.0)
    it = r["interaction"]
    assert it["diff_in_diff"] == pytest.approx(2.0)
    assert it["p"] < 0.001                       # clearly non-null


def test_interaction_null_when_effect_same_by_gender():
    # Both strata: A ~3.5 -> B ~4.5 (effect +1), with variance -> interaction ~0.
    inapp = _cohort([
        ("A", True, "F", 3, 40), ("A", True, "F", 4, 40), ("B", True, "F", 4, 40), ("B", True, "F", 5, 40),
        ("A", True, "M", 3, 40), ("A", True, "M", 4, 40), ("B", True, "M", 4, 40), ("B", True, "M", 5, 40),
    ])
    it = exploratory.run(inapp)["by_hypothesis"]["h2-comfort"]["interaction"]
    assert it["diff_in_diff"] == pytest.approx(0.0)
    assert it["p"] > 0.5


def test_interaction_none_when_a_stratum_too_small():
    inapp = _cohort([
        ("A", True, "F", 3, 20), ("A", True, "F", 4, 20), ("B", True, "F", 4, 40),
        ("A", True, "M", 3, 1),  # M stratum too small for a variance
    ])
    r = exploratory.run(inapp)["by_hypothesis"]["h2-comfort"]
    assert r["strata"]["M"] is None
    assert r["interaction"] is None


# --- on fixtures ----------------------------------------------------------

@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_runs_on_every_scenario(scenario):
    inapp, _ = simulate.simulate(scenario, seed=SEED)
    out = exploratory.run(inapp)
    assert set(out["by_hypothesis"]) == {"h1-agreement", "h2-comfort", "h3-seeking"}
    assert 0.0 <= out["coverage"]["classified_rate"] <= 1.0
