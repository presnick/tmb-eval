"""Tests for the LaTeX emitter: values match the results, the macro *set* is stable
across scenarios, placeholders on suppressed values, and the simulated-data guard."""

import os
import re

import pytest

import latex
import pipeline
import simulate

SEED = 20260703
GOLDEN = os.path.join(os.path.dirname(__file__), "golden")


def _results(scenario):
    inapp, sw = simulate.simulate(scenario, seed=SEED)
    return pipeline.analyze(inapp, sw)


def _macro_map(results):
    return {name: value for _g, name, value, _d in latex.build_macros(results).rows}


# --- values track the results ---------------------------------------------

def test_macro_values_match_results():
    res = _results("realistic")
    macros = _macro_map(res)
    w = res["tmb"]["h1-agreement"]["welch"]
    assert macros["tmbHoneDiff"] == f"{w['mean_diff']:.2f}"
    assert macros["tmbHoneNpre"] == str(w["n_pre"])
    assert macros["tmbHoneP"] == ("$<$0.0001" if w["p"] < 0.0001 else f"{w['p']:.4f}")
    assert macros["tmbHfourPooling"] == res["sway"]["h4-comfort-sway"]["sway"]["pooling_decision"]


# --- stable macro set ------------------------------------------------------

@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_macro_set_is_identical_across_scenarios(scenario):
    base = set(_macro_map(_results("realistic")))
    assert set(_macro_map(_results(scenario))) == base, "macro set drifted — a manuscript ref would break"


def test_macro_names_are_latex_legal():
    # LaTeX \newcommand names must be pure letters (no digits/underscores/hyphens).
    for name in _macro_map(_results("realistic")):
        assert re.fullmatch(r"[A-Za-z]+", name), name


# --- placeholders on suppressed values ------------------------------------

def test_ceiling_suppresses_test_macros_to_placeholder():
    macros = _macro_map(_results("ceiling"))
    assert macros["tmbHthreeFlag"] == "ceiling"
    assert macros["tmbHthreeDiff"] == latex.PLACEHOLDER
    assert macros["tmbHthreeP"] == latex.PLACEHOLDER
    # Descriptive top-box is still reported even under the ceiling branch.
    assert macros["tmbHthreeTopBoxDiff"] != latex.PLACEHOLDER


def test_lee_bounds_placeholder_when_attrition_not_tripped():
    macros = _macro_map(_results("null"))         # symmetric completion -> no bounds
    assert macros["tmbComplTripped"] == "false"
    assert macros["tmbHoneLeeLow"] == latex.PLACEHOLDER
    macros_trip = _macro_map(_results("differential_attrition"))
    assert macros_trip["tmbComplTripped"] == "true"
    assert macros_trip["tmbHoneLeeLow"] != latex.PLACEHOLDER


# --- simulated-data guard --------------------------------------------------

def test_simulated_flag_and_header():
    tex = latex.render_macros(_results("realistic"))
    assert "\\newcommand{\\tmbSimulated}{true}" in tex
    assert "SIMULATED DATA" in tex


def test_real_source_flag_is_false_and_no_warning():
    res = _results("realistic")
    res["meta"]["inapp_source"] = "db-export"
    tex = latex.render_macros(res)
    assert "\\newcommand{\\tmbSimulated}{false}" in tex
    assert "SIMULATED DATA" not in tex


# --- tables + index --------------------------------------------------------

def test_tables_are_booktabs_and_populated():
    tex = latex.render_tables(_results("realistic"))
    assert tex.count("\\begin{table}") == 3                 # confirmatory + ANCOVA + demographic
    assert "\\toprule" in tex and "\\bottomrule" in tex
    assert "\\label{tab:tmb-confirmatory}" in tex
    assert "\\label{tab:tmb-ancova}" in tex
    assert "\\label{tab:tmb-demographic}" in tex
    assert "Expected peer agreement" in tex


# --- conditional demographic macros ---------------------------------------

def test_demographic_macros_present_and_track_results():
    res = _results("baseline_gap")
    macros = _macro_map(res)
    assert macros["tmbDemographicsAvailable"] == "true"
    # ANCOVA adjusted arm effect for H2 matches the results object.
    adj = res["demographics"]["ancova"]["h2-comfort"]["adjusted"]["coef"]
    assert macros["tmbHtwoAdjDiff"] == f"{adj:.3f}"
    # The injected female-lower baseline surfaces as a negative sex baseline macro.
    assert macros["tmbBaselineSexDiff"].startswith("-")


def test_demographic_macros_placeholder_when_not_conducted():
    macros = _macro_map(_results("no_demographics"))
    assert macros["tmbDemographicsAvailable"] == "false"
    for name in ("tmbHtwoAdjDiff", "tmbHoneAdjP", "tmbBaselineSexDiff", "tmbSatisUrmP"):
        assert macros[name] == latex.PLACEHOLDER


def test_ancova_suppressed_macro_on_ceiling():
    # H3 is ceiling in this scenario → ANCOVA not conducted → placeholder.
    macros = _macro_map(_results("ceiling"))
    assert macros["tmbHthreeAdjDiff"] == latex.PLACEHOLDER
    assert macros["tmbHoneAdjDiff"] != latex.PLACEHOLDER    # H1 still conducted


def test_index_lists_every_macro():
    res = _results("realistic")
    idx = latex.render_index(res)
    for name in _macro_map(res):
        assert f"`\\{name}`" in idx


# --- golden drift guard ----------------------------------------------------

@pytest.mark.parametrize("suffix", ["results.tex", "results-tables.tex", "results-macros.md"])
def test_realistic_latex_matches_golden(suffix):
    with open(os.path.join(GOLDEN, f"realistic.{suffix}"), encoding="utf-8") as fh:
        expected = fh.read()
    res = _results("realistic")
    actual = {
        "results.tex": latex.render_macros,
        "results-tables.tex": latex.render_tables,
        "results-macros.md": latex.render_index,
    }[suffix](res)
    assert actual == expected, f"realistic.{suffix} drifted; regenerate with `python latex.py realistic --out-dir tests/golden`"
