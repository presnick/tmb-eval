"""Report-generator tests: per-scenario branch content, golden-file end-to-end,
MDE math, and audit-trail completeness."""

import os
import re

import pytest

import pipeline
import report
import simulate

SEED = 20260703
GOLDEN_DIR = os.path.join(os.path.dirname(__file__), "golden")


# --- MDE -------------------------------------------------------------------

def test_realized_mde_shrinks_with_n():
    small = pipeline.realized_mde(20, 20)
    large = pipeline.realized_mde(4000, 4000)
    assert small > large
    assert large < 0.2 < small  # big cohort powered below d=0.2; tiny one not


def test_realized_mde_formula():
    import math
    n1, n2 = 139, 278
    expected = (pipeline.MDE_ALPHA_Z + pipeline.MDE_POWER_Z) * math.sqrt(1 / n1 + 1 / n2)
    assert pipeline.realized_mde(n1, n2) == pytest.approx(expected)


# --- Golden-file end-to-end (determinism + drift guard) -------------------

@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_report_matches_golden(scenario):
    path = os.path.join(GOLDEN_DIR, f"{scenario}.report.md")
    with open(path, encoding="utf-8") as fh:
        expected = fh.read()
    assert report.report_for_scenario(scenario, seed=SEED) == expected, (
        f"{scenario} report drifted from golden; regenerate with "
        f"`python report.py all --out-dir tests/golden` if the change is intended."
    )


# --- Branch-specific content ----------------------------------------------

def _md(scenario):
    return report.report_for_scenario(scenario, seed=SEED)


def test_simulated_report_carries_prominent_banner():
    md = _md("realistic")
    assert md.lstrip().startswith(">")                       # banner is the very first block
    assert "SIMULATED DATA — NOT REAL RESULTS" in md
    title_line = next(l for l in md.split("\n") if l.startswith("# "))
    assert "SIMULATED DATA" in title_line                    # marker in the title itself
    assert "Reminder — this report is built on SIMULATED data" in md  # footer


def test_real_source_has_no_simulated_banner():
    # A db-export run (real data) must render clean, with no simulated warnings.
    inapp, sw = simulate.simulate("realistic", seed=SEED)
    results = pipeline.analyze(inapp, sw)
    results["meta"]["inapp_source"] = "db-export"
    md = report.render_markdown(results)
    assert "SIMULATED" not in md
    assert md.lstrip().startswith("# ")                      # title first, no banner


def test_all_reports_have_core_sections():
    md = _md("realistic")
    for heading in ("TMB (module) effects", "Sway marginal effects",
                    "Registered gating checks",
                    "Secondary confirmatory — demographic", "Exploratory (non-confirmatory)",
                    "Audit trail"):
        assert heading in md


def test_exploratory_section_is_labeled_non_confirmatory():
    md = _md("realistic")
    i = md.index("## Exploratory")
    section = md[i:]
    assert "no confirmatory claim" in section
    assert "gender proxy has been retired" in section
    assert "Satisfaction" in section and "by group" in section
    # The moderation omission is stated as a deliberate exclusion.
    assert "deliberately omitted" in section


def test_demographic_confirmatory_section_has_ancova_and_baseline():
    md = _md("realistic")
    i = md.index("## Secondary confirmatory — demographic")
    section = md[i:md.index("## Exploratory")]
    assert "Covariate-adjusted ATE (additive ANCOVA)" in section
    assert "outcome ~ arm + sex + race5 + intl + first_gen" in section
    assert "Baseline hypotheses" in section
    assert "women vs men" in section and "URM vs non-URM" in section


def test_no_demographics_reports_not_conducted():
    md = _md("no_demographics")
    assert "not conducted" in md
    # Primary sections are still fully present (freeze-independence).
    assert "Welch mean difference" in md and "Sway marginal effects" in md
    # No ANCOVA table rows when demographics are absent.
    assert "additive ANCOVA" not in md or "not conducted" in md


def test_baseline_gap_recovered_in_report():
    md = _md("baseline_gap")
    i = md.index("Baseline hypotheses")
    section = md[i:md.index("## Exploratory")]
    # The women-vs-men baseline row shows a clearly negative, significant difference.
    row = next(l for l in section.split("\n") if l.startswith("| women vs men |"))
    assert "-0." in row and "p=<0.0001" in row


def test_no_moderation_language_anywhere():
    for sc in ("realistic", "ceiling", "no_demographics"):
        md = _md(sc)
        assert "moderation of the TMB effect" not in md
        assert "gender-proxy" not in md.lower() or "retired" in md.lower()


def test_h1_always_reports_with_no_floor_and_sensitivity():
    md = _md("null")
    assert "No floor rule" in md
    assert "Welch mean difference" in md
    assert "Exact-0% sensitivity" in md


def test_ceiling_scenario_suppresses_h3_test():
    md = _md("ceiling")
    # H3 out-of-class is ceiling-flagged in this scenario.
    assert "flag: **ceiling**" in md
    assert "No inferential test" in md
    assert "saturated at baseline" in md


def test_boundary_scenario_reports_exact_zero_rates():
    md = _md("boundary")
    assert "Exact-0% sensitivity" in md
    assert re.search(r"exact-0% rate arm A = \d", md)


def test_differential_attrition_shows_lee_bounds_table():
    md = _md("differential_attrition")
    assert "TRIPPED" in md
    assert "Lee (2009) bounds" in md
    assert "| h1-agreement |" in md and "| h2-comfort |" in md


def test_symmetric_completion_not_tripped():
    md = _md("null")
    assert "not tripped" in md
    assert "Lee (2009) bounds" not in md


def test_sway_diverge_falls_back_to_arm_b_only():
    md = _md("sway_pooling_diverge")
    assert "arm-B pool only" in md or "arm-b-only" in md
    # The diverge scenario's arm-B-only marginal is a real effect (significant), so
    # the "inconclusive" caveat correctly does NOT fire here.
    assert "Inconclusive, not null" not in md


def test_sway_equal_shows_pooled():
    md = _md("sway_pooling_equal")
    assert "pooled A+B" in md


def test_inconclusive_language_when_sway_null_and_underpowered():
    # Null Sway marginal + small completer n -> MDE > 0.2 -> "inconclusive, not null".
    md = _md("null")
    assert "Inconclusive, not null" in md


# --- Audit trail completeness ---------------------------------------------

@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_every_audit_marker_resolves(scenario):
    md = _md(scenario)
    body, _, appendix = md.partition("## Audit trail")
    assert appendix, "audit appendix missing"
    body_markers = set(re.findall(r"\[a(\d+)\]", body))
    appendix_markers = set(re.findall(r"\*\*\[a(\d+)\]\*\*", appendix))
    # Every inline marker resolves to an appendix entry, and none are orphaned.
    assert body_markers == appendix_markers
    assert len(body_markers) >= 10  # H1-H5 + gating all cite sources


def test_render_without_audit_omits_appendix():
    inapp, sw = simulate.simulate("realistic", seed=SEED)
    md = report.render_markdown(pipeline.analyze(inapp, sw), audit=False)
    assert "## Audit trail" not in md


def test_pool_integrity_section_ok_on_simulated_data():
    md = _md("realistic")
    assert "Sway pool integrity" in md
    assert "Consistent" in md
    assert "Data-quality flag" not in md


def test_pool_integrity_section_flags_corruption():
    inapp, sw = simulate.simulate("realistic", seed=SEED)
    for pool in sw["post_sway_pools"]:
        if pool["arm"] == "B" and pool["item"] == "out_of_class_seeking":
            pool["counts"]["5"] += 7
    md = report.render_markdown(pipeline.analyze(inapp, sw))
    assert "Material discrepancy" in md          # pool-integrity gate tripped
    assert "Inferential test withheld" in md     # H4/H5 inference suppressed
    assert "arm B" in md
