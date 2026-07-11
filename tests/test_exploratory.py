"""Tests for the exploratory demographic group-difference looks (§5.7,
non-confirmatory, main-effect only). The retired gender-proxy moderation is gone."""

import itertools

import pytest

import exploratory
import simulate

SEED = 20260703
_counter = itertools.count()


def _p(arm, completed, demo, sat=4, inc=3):
    return {
        "user_ref": f"u{next(_counter)}",
        "arm": arm, "started": True, "completed": completed,
        "satisfaction": sat if completed else None,
        "responses": {"peer_agreement": 50, "in_class_comfort": inc, "out_of_class_seeking": 3},
        "demographics": demo,
    }


def _demo(sex="female", urm=False, intl=False, first_gen=False, race5="White"):
    return {"sex": sex, "race5": race5, "urm": urm, "intl": intl, "first_gen": first_gen}


def _cohort(parts, with_demographics=True):
    if not with_demographics:
        for p in parts:
            p.pop("demographics", None)
    return {
        "schema_version": "inapp-eval-1", "cohort": "2026",
        "generated_at": "2026-09-15T12:00:00Z", "source": "simulate",
        "participants": parts,
    }


# --- conditional gating ---------------------------------------------------

def test_not_conducted_without_demographics():
    parts = [_p("A", True, _demo()) for _ in range(20)]
    out = exploratory.run(_cohort(parts, with_demographics=False))
    assert out == {"available": False}


def test_available_with_demographics():
    parts = ([_p("A", True, _demo(sex="female")) for _ in range(15)]
             + [_p("A", True, _demo(sex="male")) for _ in range(15)])
    out = exploratory.run(_cohort(parts))
    assert out["available"] is True
    assert set(out["satisfaction_by_group"]) == {"sex", "urm", "intl", "firstgen"}
    assert set(out["baseline_other"]) == {"peer_agreement", "out_of_class_seeking"}


# --- no moderation/interaction anywhere -----------------------------------

def test_no_interaction_keys_in_output():
    parts = ([_p("A", True, _demo(sex="female")) for _ in range(15)]
             + [_p("B", True, _demo(sex="male")) for _ in range(15)])
    out = exploratory.run(_cohort(parts))
    blob = repr(out)
    assert "interaction" not in blob and "diff_in_diff" not in blob


# --- small-cell suppression -----------------------------------------------

def test_small_cell_group_suppressed():
    # Only 5 international completers (< k=10) → the intl contrast is suppressed.
    parts = ([_p("A", True, _demo(intl=True)) for _ in range(5)]
             + [_p("A", True, _demo(intl=False)) for _ in range(30)])
    out = exploratory.run(_cohort(parts))
    intl = out["baseline_other"]["peer_agreement"]["intl"]
    assert intl["suppressed"] is True
    assert intl["welch"] is None


# --- on fixtures ----------------------------------------------------------

@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_runs_on_every_scenario(scenario):
    inapp, _ = simulate.simulate(scenario, seed=SEED)
    out = exploratory.run(inapp)
    if scenario == "no_demographics":
        assert out == {"available": False}
    else:
        assert out["available"] is True
        assert 0.0 <= out["coverage"]["fields"]["sex"]["coverage_rate"] <= 1.0
