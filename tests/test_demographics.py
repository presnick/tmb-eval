"""Tests for the shared demographic machinery (§4.4): group contrasts with k-anon
suppression, the additive ANCOVA (§5.1a), coverage, and conditional gating. All are
main effects — a grep guard confirms no interaction/moderation code."""

import itertools
import pathlib

import pytest

import canonical
import comparisons
import demographics
import simulate

SEED = 20260703
_counter = itertools.count()


def _demo(sex="female", urm=False, intl=False, first_gen=False, race5="White"):
    return {"sex": sex, "race5": race5, "urm": urm, "intl": intl, "first_gen": first_gen}


def _p(arm, completed, demo, inc=3, sat=4):
    return {
        "user_ref": f"u{next(_counter)}",
        "arm": arm, "started": True, "completed": completed,
        "satisfaction": sat if completed else None,
        "responses": {"peer_agreement": 50, "in_class_comfort": inc, "out_of_class_seeking": 3},
        "demographics": demo,
    }


SEX = next(g for g in demographics.GROUPS if g["id"] == "sex")


# --- group_difference -----------------------------------------------------

def test_group_difference_recovers_focal_minus_reference():
    # Women in_class_comfort ~2, men ~4 → focal − reference ≈ -2.
    parts = ([_p("A", True, _demo(sex="female"), inc=2) for _ in range(30)]
             + [_p("A", True, _demo(sex="male"), inc=4) for _ in range(30)])
    gd = demographics.group_difference(parts, SEX, "in_class_comfort", arm="A")
    assert gd["n_focal"] == 30 and gd["n_reference"] == 30
    assert gd["diff"] == pytest.approx(-2.0)
    assert gd["suppressed"] is False


def test_group_difference_suppressed_below_k():
    parts = ([_p("A", True, _demo(sex="female"), inc=2) for _ in range(9)]   # < k=10
             + [_p("A", True, _demo(sex="male"), inc=4) for _ in range(30)])
    gd = demographics.group_difference(parts, SEX, "in_class_comfort", arm="A")
    assert gd["suppressed"] is True and gd["welch"] is None
    assert "k=10" in gd["suppressed_reason"]


def test_group_difference_complete_case_drops_missing_field():
    parts = ([_p("A", True, _demo(sex="female"), inc=2) for _ in range(12)]
             + [_p("A", True, _demo(sex="male"), inc=4) for _ in range(12)]
             + [_p("A", True, _demo(sex=None), inc=1) for _ in range(12)])   # missing sex → dropped
    gd = demographics.group_difference(parts, SEX, "in_class_comfort", arm="A")
    assert gd["n_focal"] == 12 and gd["n_reference"] == 12   # the null-sex rows excluded


def test_group_difference_arm_filter():
    parts = ([_p("A", True, _demo(sex="female"), inc=2) for _ in range(15)]
             + [_p("B", True, _demo(sex="female"), inc=5) for _ in range(15)]
             + [_p("A", True, _demo(sex="male"), inc=4) for _ in range(15)]
             + [_p("B", True, _demo(sex="male"), inc=5) for _ in range(15)])
    gd = demographics.group_difference(parts, SEX, "in_class_comfort", arm="A")
    assert gd["mean_focal"] == pytest.approx(2.0)   # only arm-A rows counted


# --- direction annotation (§5.1b: wrong-direction must not read as support) ---

def test_group_difference_direction_supported_when_aligned():
    # Women (focal) lower than men, predicted "lower" → supported.
    parts = ([_p("A", True, _demo(sex="female"), inc=2) for _ in range(30)]
             + [_p("A", True, _demo(sex="male"), inc=4) for _ in range(30)])
    gd = demographics.group_difference(parts, SEX, "in_class_comfort", arm="A", predicted="lower")
    assert gd["observed_direction"] == "lower"
    assert gd["direction_supported"] is True


def test_group_difference_direction_flagged_when_opposite():
    # Women (focal) HIGHER than men, predicted "lower" → not supported (wrong direction).
    parts = ([_p("A", True, _demo(sex="female"), inc=4) for _ in range(30)]
             + [_p("A", True, _demo(sex="male"), inc=2) for _ in range(30)])
    gd = demographics.group_difference(parts, SEX, "in_class_comfort", arm="A", predicted="lower")
    assert gd["observed_direction"] == "higher"
    assert gd["direction_supported"] is False


def test_group_difference_exploratory_has_no_direction_verdict():
    # Exploratory looks pass predicted="none" → no registered direction to contradict.
    parts = ([_p("A", True, _demo(sex="female"), inc=4) for _ in range(30)]
             + [_p("A", True, _demo(sex="male"), inc=2) for _ in range(30)])
    gd = demographics.group_difference(parts, SEX, "in_class_comfort", arm="A", predicted="none")
    assert "direction_supported" not in gd
    assert "observed_direction" not in gd


# --- additive ANCOVA ------------------------------------------------------

def test_ancova_recovers_arm_effect_and_reports_unadjusted():
    inapp, _ = simulate.simulate("realistic", seed=SEED)
    a = demographics.additive_ancova(inapp["participants"], "in_class_comfort")
    assert a is not None
    assert a["n"] == a["n_A"] + a["n_B"]
    # Adjusted and unadjusted-on-subsample should be close (covariates ⟂ arm).
    assert a["adjusted"]["coef"] == pytest.approx(a["unadjusted_subsample"]["mean_diff"], abs=0.1)


def test_ancova_none_without_demographics():
    inapp, _ = simulate.simulate("no_demographics", seed=SEED)
    assert demographics.additive_ancova(inapp["participants"], "in_class_comfort") is None


def test_ancova_direction_annotation_present_when_predicted():
    # §5.1a makes the "same directional claim as the primary" → the adjusted arm effect
    # carries the same wrong-direction guard when a prediction is supplied.
    inapp, _ = simulate.simulate("realistic", seed=SEED)
    a = demographics.additive_ancova(inapp["participants"], "in_class_comfort", predicted="increase")
    assert a["predicted_direction"] == "increase"
    assert a["observed_direction"] in ("increase", "decrease", "none")
    assert a["direction_supported"] == (a["observed_direction"] == "increase")


def test_ancova_no_direction_fields_without_predicted():
    inapp, _ = simulate.simulate("realistic", seed=SEED)
    a = demographics.additive_ancova(inapp["participants"], "in_class_comfort")
    assert "direction_supported" not in a


def test_baseline_gap_recovered_in_confirmatory_tier():
    # The injected female −0.5 baseline shift is recovered by the confirmatory
    # arm-A in-class-comfort sex contrast (and is significant at this N).
    inapp, _ = simulate.simulate("baseline_gap", seed=SEED)
    tmb = comparisons.run_tmb(inapp)
    demo = comparisons.run_demographic_confirmatory(inapp, tmb)
    sex = demo["baseline"]["sex"]
    assert sex["diff"] == pytest.approx(-0.5, abs=0.15)
    assert sex["welch"]["p"] < 0.001


def test_confirmatory_none_without_demographics():
    inapp, _ = simulate.simulate("no_demographics", seed=SEED)
    tmb = comparisons.run_tmb(inapp)
    assert comparisons.run_demographic_confirmatory(inapp, tmb) is None


def test_ancova_suppressed_on_ceiling_item():
    # H3 out-of-class is ceiling-flagged in the `ceiling` scenario → ANCOVA mirrors
    # the primary suppression rather than reporting a test on a saturated item.
    inapp, _ = simulate.simulate("ceiling", seed=SEED)
    tmb = comparisons.run_tmb(inapp)
    demo = comparisons.run_demographic_confirmatory(inapp, tmb)
    assert demo["ancova"]["h3-seeking"]["conducted"] is False
    assert demo["ancova"]["h3-seeking"]["reason"] == "ceiling"
    assert demo["ancova"]["h1-agreement"]["conducted"] is True


# --- coverage -------------------------------------------------------------

def test_coverage_counts_present_and_suppresses_small_race_cells():
    parts = ([_p("A", True, _demo(race5="White")) for _ in range(20)]
             + [_p("A", True, _demo(race5="Black")) for _ in range(5)]     # < k → suppressed count
             + [_p("A", True, _demo(sex=None, race5=None)) for _ in range(3)])
    cov = demographics.coverage(parts)
    assert cov["n_completers"] == 28
    assert cov["fields"]["race5"]["n_present"] == 25
    assert cov["race5_counts"]["White"] == 20
    assert cov["race5_counts"]["Black"] is None       # 5 < k=10 → suppressed


# --- no moderation code (grep guard) --------------------------------------

def test_no_interaction_or_moderation_code_in_demographic_modules():
    # The word "moderation" appears in prose (documenting the deliberate omission);
    # what must be gone is moderation *code* — the old identifiers and any crossed
    # (interaction) term in the ANCOVA formula, which is additive by design.
    root = pathlib.Path(__file__).resolve().parent.parent
    for name in ("demographics.py", "exploratory.py", "comparisons.py"):
        src = (root / name).read_text()
        for banned in ("diff_in_diff", "gender_proxy", "_moderation", "GENDER_VALUES"):
            assert banned not in src, f"{name} still references {banned!r}"


def test_ancova_formula_is_additive_not_crossed():
    src = (pathlib.Path(__file__).resolve().parent.parent / "demographics.py").read_text()
    assert "C(arm) + C(sex) + C(race5) + intl + first_gen" in src   # additive
    assert "C(arm) *" not in src and "C(arm)*" not in src           # no interaction
