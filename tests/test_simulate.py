"""Tests for the simulator: every scenario emits valid canonical fixtures, output
is deterministic per seed, and the two formats are join-consistent."""

import pytest

import canonical
import simulate

SEED = 20260703


@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_scenario_emits_valid_canonical_pair(scenario):
    inapp, sway = simulate.simulate(scenario, seed=SEED)
    canonical.validate_inapp(inapp)   # raises on any violation
    canonical.validate_sway(sway)
    assert inapp["source"] == "simulate"
    assert inapp["participants"], "expected a non-empty cohort"


@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_simulation_is_deterministic(scenario):
    a_inapp, a_sway = simulate.simulate(scenario, seed=SEED)
    b_inapp, b_sway = simulate.simulate(scenario, seed=SEED)
    assert a_inapp == b_inapp
    assert a_sway == b_sway


def test_different_seed_changes_output():
    a, _ = simulate.simulate("realistic", seed=1)
    b, _ = simulate.simulate("realistic", seed=2)
    assert a != b


@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_inapp_ordered_by_user_ref(scenario):
    inapp, _ = simulate.simulate(scenario, seed=SEED)
    refs = [p["user_ref"] for p in inapp["participants"]]
    assert refs == sorted(refs)


@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_arm_split_is_balanced(scenario):
    inapp, _ = simulate.simulate(scenario, seed=SEED)
    arms = [p["arm"] for p in inapp["participants"]]
    assert arms.count("A") == arms.count("B")  # exact 1:1 by construction


@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_sway_flags_reference_real_completers(scenario):
    inapp, sway = simulate.simulate(scenario, seed=SEED)
    completer_refs = {p["user_ref"] for p in inapp["participants"] if p["completed"]}
    flag_refs = {f["user_ref"] for f in sway["completion_flags"]}
    # Referral (a completion flag) is only issued to module completers.
    assert flag_refs <= completer_refs


@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_arm_b_noncompleters_have_no_responses(scenario):
    # Arm B answers only at the end, so a non-completing arm-B participant has no
    # eval responses; arm-A starters answer up front, so they do.
    inapp, _ = simulate.simulate(scenario, seed=SEED)
    for p in inapp["participants"]:
        if p["arm"] == "B" and not p["completed"]:
            assert all(v is None for v in p["responses"].values())


def test_pool_counts_match_sway_completer_count():
    # Each Sway-completer contributes exactly one response per engagement item, so
    # the per-item pool total across arms equals the number of completed flags.
    inapp, sway = simulate.simulate("sway_pooling_equal", seed=SEED)
    n_sway_completers = sum(1 for f in sway["completion_flags"] if f["completed"])
    for item in canonical.ENGAGEMENT_ITEMS:
        total = sum(
            sum(pool["counts"].values())
            for pool in sway["post_sway_pools"]
            if pool["item"] == item
        )
        assert total == n_sway_completers


def test_differential_attrition_scenario_has_lower_arm_a_completion():
    inapp, _ = simulate.simulate("differential_attrition", seed=SEED)
    def rate(arm):
        rows = [p for p in inapp["participants"] if p["arm"] == arm]
        return sum(p["completed"] for p in rows) / len(rows)
    assert rate("A") < rate("B") - 0.1  # materially lower


@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_gender_proxy_emitted_and_valid(scenario):
    inapp, _ = simulate.simulate(scenario, seed=SEED)
    genders = [p["gender_proxy"] for p in inapp["participants"]]
    assert all(g in canonical.GENDER_VALUES for g in genders)
    # Both classified strata and some unknowns are present at the default rates.
    assert {"F", "M"} <= set(genders)


def test_boundary_scenario_has_exact_zero_cluster():
    inapp, _ = simulate.simulate("boundary", seed=SEED)
    zeros = sum(
        1 for p in inapp["participants"]
        if p["responses"]["peer_agreement"] == 0
    )
    assert zeros > 0
