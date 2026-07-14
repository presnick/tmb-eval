"""Tests for the Sway marginal machinery: expand, baseline join, arm-invariance /
pooling gate (both directions), and H4/H5 on scenario fixtures."""

import pytest

import decision_rule as dr
import simulate
import sway


# --- helpers --------------------------------------------------------------

def _counts_from_mean(top_heavy: bool) -> dict:
    # Two easily-distinguished shapes for the pooling-gate unit tests.
    if top_heavy:
        return {"1": 1, "2": 2, "3": 5, "4": 40, "5": 52}   # mean ~4.4
    return {"1": 30, "2": 40, "3": 20, "4": 8, "5": 2}       # mean ~2.1


def _sway_obj(a_counts, b_counts, *, flags=None):
    return {
        "schema_version": "sway-return-1",
        "cohort": "2026",
        "generated_at": "2026-09-15T12:00:00Z",
        "completion_flags": flags if flags is not None else [],
        "post_sway_pools": [
            {"arm": "A", "item": "in_class_comfort", "counts": a_counts},
            {"arm": "A", "item": "out_of_class_seeking", "counts": a_counts},
            {"arm": "B", "item": "in_class_comfort", "counts": b_counts},
            {"arm": "B", "item": "out_of_class_seeking", "counts": b_counts},
        ],
    }


# --- expand_counts --------------------------------------------------------

def test_expand_counts():
    assert sway.expand_counts({"1": 2, "2": 0, "3": 1, "4": 0, "5": 3}) == [1, 1, 3, 5, 5, 5]


# --- arm-invariance / pooling gate (deterministic) ------------------------

def test_invariance_equal_pools_pool():
    same = _counts_from_mean(top_heavy=True)
    inv = sway.arm_invariance_check(_sway_obj(same, dict(same)), "in_class_comfort")
    assert inv["decision"] == sway.POOL
    assert inv["triggered_by"] == []


def test_invariance_divergent_pools_fall_back():
    inv = sway.arm_invariance_check(
        _sway_obj(_counts_from_mean(True), _counts_from_mean(False)), "in_class_comfort"
    )
    assert inv["decision"] == sway.ARM_B_ONLY
    assert inv["triggered_by"]  # non-empty: p and/or gap tripped


def test_invariance_empty_arm_a_falls_back():
    empty = {"1": 0, "2": 0, "3": 0, "4": 0, "5": 0}
    inv = sway.arm_invariance_check(_sway_obj(empty, _counts_from_mean(True)), "in_class_comfort")
    assert inv["decision"] == sway.ARM_B_ONLY
    assert "empty-pool" in inv["triggered_by"]


def test_post_sway_values_honours_decision():
    obj = _sway_obj(_counts_from_mean(True), _counts_from_mean(True))
    pooled = sway.post_sway_values(obj, "in_class_comfort", sway.POOL)
    b_only = sway.post_sway_values(obj, "in_class_comfort", sway.ARM_B_ONLY)
    assert len(pooled) == 2 * len(b_only)  # A + B vs B only


# --- baseline join --------------------------------------------------------

def test_baseline_is_arm_b_sway_completers_only():
    inapp = {
        "participants": [
            # arm B, module-completer, Sway-completer -> included
            {"user_ref": "r1", "arm": "B", "completed": True,
             "responses": {"in_class_comfort": 4, "out_of_class_seeking": 3, "peer_agreement": None}},
            # arm B, module-completer, but NOT a Sway-completer -> excluded
            {"user_ref": "r2", "arm": "B", "completed": True,
             "responses": {"in_class_comfort": 5, "out_of_class_seeking": 3, "peer_agreement": None}},
            # arm A Sway-completer -> excluded (baseline is arm B only)
            {"user_ref": "r3", "arm": "A", "completed": True,
             "responses": {"in_class_comfort": 2, "out_of_class_seeking": 3, "peer_agreement": None}},
        ]
    }
    sw = _sway_obj(
        _counts_from_mean(True), _counts_from_mean(True),
        flags=[{"user_ref": "r1", "completed": True},
               {"user_ref": "r2", "completed": False},
               {"user_ref": "r3", "completed": True}],
    )
    assert sway.sway_baseline_values(inapp, sw, "in_class_comfort") == [4]


def test_sway_baseline_integrity_ok_when_no_missing():
    inapp = {"participants": [
        {"user_ref": "r1", "arm": "B", "completed": True,
         "responses": {"in_class_comfort": 4, "out_of_class_seeking": 3, "peer_agreement": None}},
    ]}
    sw = _sway_obj(_counts_from_mean(True), _counts_from_mean(True),
                   flags=[{"user_ref": "r1", "completed": True}])
    r = sway.sway_baseline_integrity(inapp, sw)
    assert r["ok"] is True
    assert r["n_eligible"] == 1


def test_sway_baseline_integrity_flags_missing_item():
    # FB-4 sibling: a NULL among arm-B Sway-completers is structurally impossible.
    inapp = {"participants": [
        {"user_ref": "r1", "arm": "B", "completed": True,
         "responses": {"in_class_comfort": None, "out_of_class_seeking": 3, "peer_agreement": None}},
    ]}
    sw = _sway_obj(_counts_from_mean(True), _counts_from_mean(True),
                   flags=[{"user_ref": "r1", "completed": True}])
    r = sway.sway_baseline_integrity(inapp, sw)
    assert r["ok"] is False
    assert any("in_class_comfort" in m for m in r["shortfalls"])


def test_run_sway_suppresses_inference_on_material_integrity_failure():
    # Corrupt a pool so completer count != pool n by more than the tolerance → the
    # mechanized gate suppresses H4/H5 inference (null welch/mw), keeping descriptives.
    inapp, sw = simulate.simulate("realistic", seed=20260703)
    for pool in sw["post_sway_pools"]:
        if pool["arm"] == "B" and pool["item"] == "out_of_class_seeking":
            pool["counts"]["5"] += 25
    r = sway.run_sway(inapp, sw)
    for res in r.values():
        assert res["integrity_failed"] is True
        assert res["welch"] is None
        assert res["mann_whitney"] is None
        assert res["top_box_diff"] is not None      # descriptive retained


def test_run_sway_off_by_one_within_tolerance_does_not_suppress():
    # A single-record discrepancy is within the max(0.5%, 1 record) floor → no gate.
    inapp, sw = simulate.simulate("realistic", seed=20260703)
    for pool in sw["post_sway_pools"]:
        if pool["arm"] == "B" and pool["item"] == "out_of_class_seeking":
            pool["counts"]["5"] += 1
    r = sway.run_sway(inapp, sw)
    assert all(res["integrity_failed"] is False for res in r.values())


# --- H4/H5 on fixtures ----------------------------------------------------

def test_pooling_scenarios_flip_decision():
    eq_inapp, eq_sway = simulate.simulate("sway_pooling_equal", seed=20260703)
    dv_inapp, dv_sway = simulate.simulate("sway_pooling_diverge", seed=20260703)
    eq = sway.run_sway(eq_inapp, eq_sway)
    dv = sway.run_sway(dv_inapp, dv_sway)
    assert eq["h4-comfort-sway"]["sway"]["pooling_decision"] == sway.POOL
    assert dv["h4-comfort-sway"]["sway"]["pooling_decision"] == sway.ARM_B_ONLY
    # Pooling uses both arms -> larger post_n than the arm-B-only fallback.
    assert eq["h4-comfort-sway"]["sway"]["post_n"] > dv["h4-comfort-sway"]["sway"]["post_n"]


def test_run_sway_returns_h4_h5_with_expected_shape():
    inapp, sw = simulate.simulate("realistic", seed=20260703)
    results = sway.run_sway(inapp, sw)
    assert set(results) == {"h4-comfort-sway", "h5-seeking-sway"}
    for r in results.values():
        assert r["contrast"] == "sway-marginal"
        assert r["predicted_direction"] == "increase"
        assert "arm_invariance" in r["sway"]
        assert r["sway"]["baseline_n"] > 0


def test_sway_ceiling_baseline_suppresses_test():
    inapp, sw = simulate.simulate("ceiling", seed=20260703)
    r = sway.run_sway(inapp, sw)["h5-seeking-sway"]
    assert r["flag"] == dr.CEILING
    assert r["welch"] is None
    assert "ceiling_note" in r


def test_pool_used_matches_decision():
    inapp, sw = simulate.simulate("sway_pooling_equal", seed=20260703)
    r = sway.run_sway(inapp, sw)["h4-comfort-sway"]
    assert r["sway"]["pools_used"] == ["A", "B"]


# --- pool-integrity check (completion <=> pool-inclusion contract) ---------

@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_pool_integrity_passes_on_simulated_data(scenario):
    # The simulator satisfies the biconditional by construction, so every scenario
    # is consistent.
    inapp, sw = simulate.simulate(scenario, seed=20260703)
    integ = sway.pool_integrity_check(inapp, sw)
    assert integ["ok"], integ["mismatches"]
    # Per arm, completer count equals each item's pool n.
    for arm in ("A", "B"):
        n_comp = integ["per_arm"][arm]["n_completers"]
        assert all(n == n_comp for n in integ["per_arm"][arm]["pool_n"].values())


def test_pool_integrity_flags_a_dropped_record():
    inapp, sw = simulate.simulate("realistic", seed=20260703)
    # Corrupt one arm-A in_class pool count -> completer/pool mismatch.
    for pool in sw["post_sway_pools"]:
        if pool["arm"] == "A" and pool["item"] == "in_class_comfort":
            pool["counts"]["3"] += 5  # 5 phantom responses
    integ = sway.pool_integrity_check(inapp, sw)
    assert not integ["ok"]
    assert any("arm A" in m for m in integ["mismatches"])


def test_pool_integrity_flags_unknown_completer_ref():
    inapp, sw = simulate.simulate("realistic", seed=20260703)
    sw["completion_flags"].append({"user_ref": "not-in-our-records", "completed": True})
    integ = sway.pool_integrity_check(inapp, sw)
    assert not integ["ok"]
    assert integ["unknown_refs"] >= 1
