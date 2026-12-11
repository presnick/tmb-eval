"""No-Sway (H4/H5 deferred) runs: `pipeline.analyze(inapp, None)`.

H1-H3, attrition, in-app integrity and the demographic tiers must be identical to a
run with Sway, because none of them read the Sway object. The Sway blocks are marked
deferred, the report says so, and the LaTeX macro set is unchanged with `--` values.
See docs/DEVIATIONS.md, 2026-12-11.
"""

import pytest

import latex
import pipeline
import report
import simulate

SEED = 20260703
SWAY_KEYS = ("sway", "sway_integrity", "sway_baseline_integrity")


def _both(scenario="realistic"):
    inapp, sw = simulate.simulate(scenario, seed=SEED)
    return pipeline.analyze(inapp, sw), pipeline.analyze(inapp, None)


def _macro_map(results):
    return {name: value for _g, name, value, _d in latex.build_macros(results).rows}


@pytest.mark.parametrize("scenario", simulate.SCENARIO_NAMES)
def test_non_sway_results_identical_with_and_without_sway(scenario):
    with_sway, no_sway = _both(scenario)
    for key in with_sway:
        if key in SWAY_KEYS or key == "meta":
            continue
        assert no_sway[key] == with_sway[key], key
    assert {k: v for k, v in no_sway["meta"].items() if k != "sway_generated_at"} == \
        {k: v for k, v in with_sway["meta"].items() if k != "sway_generated_at"}


def test_sway_blocks_are_deferred():
    _, no_sway = _both()
    assert pipeline.is_sway_deferred(no_sway)
    for key in SWAY_KEYS:
        assert no_sway[key] == {"status": "deferred", "reason": pipeline.SWAY_DEFERRED_REASON}
    assert no_sway["meta"]["sway_generated_at"] is None


def test_with_sway_is_not_deferred():
    with_sway, _ = _both()
    assert not pipeline.is_sway_deferred(with_sway)


def test_report_renders_deferred_h4_h5():
    with_sway, no_sway = _both()
    md = report.render_markdown(no_sway)
    assert "Deferred: Sway data not yet received" in md
    assert "Sway: **deferred**" in md
    assert "Pooling decision" not in md and "Realized MDE" not in md
    assert "Sway pool integrity" not in md
    # H1-H3 sections are byte-identical to the with-Sway report.
    full = report.render_markdown(with_sway)
    tmb_section = full.split("## Sway marginal effects")[0].split("## TMB (module) effects")[1]
    assert tmb_section in md


def test_latex_macro_set_unchanged_and_sway_values_placeholder():
    with_sway, no_sway = _both()
    full, deferred = _macro_map(with_sway), _macro_map(no_sway)
    assert list(deferred) == list(full), "macro set or order drifted"
    for name, value in deferred.items():
        if name.startswith(("tmbHfour", "tmbHfive")) or name == "tmbSwayIntegrityOK":
            assert value == latex.PLACEHOLDER, name
        else:
            assert value == full[name], name


def test_latex_tables_mark_h4_h5_deferred():
    _, no_sway = _both()
    tables = latex.render_tables(no_sway)
    assert tables.count("deferred (no Sway data)") == 2
