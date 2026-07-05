"""Report generator — renders the structured results from `pipeline.analyze` into a
pre-registered Markdown report.

Follows the pre-registration's output structure:

- **TMB effects (H1–H3)** with the item-type branches: H1 always-report + exact-0%
  sensitivity (no floor); H2/H3 `ok` (full Welch + M–W + top-box CI) vs `ceiling`
  (descriptive-only, no inferential test).
- **Sway marginal (H4–H5)** with the pooling-decision narrative, the realized-MDE
  row and the "inconclusive, not null" language when MDE > d = 0.2, and the same
  engagement branches keyed on the Sway-completer baseline.
- **Registered gating checks** — completion-by-arm (+ any Lee bounds) and the Sway
  arm-invariance/pooling summary.
- **Audit appendix** — every headline figure carries a `[a#]` tag resolving to the
  computation + data source that produced it.

Deterministic: all numbers are formatted to fixed precision so the output is stable
for golden-file tests.
"""

from __future__ import annotations

import math
from typing import Any

import decision_rule as dr
import pipeline
import simulate
import sway

# queries.sql section a figure ultimately traces to (real-data provenance).
_Q_TMB = "queries.sql:tmb_responses"
_Q_START = "queries.sql:starter_counts"
_Q_SWAY = "sway-return-1 pools (via sway_adapter)"


# ---------------------------------------------------------------------------
# Formatting
# ---------------------------------------------------------------------------

def _f(x: float, nd: int = 3) -> str:
    if x is None or (isinstance(x, float) and (math.isnan(x))):
        return "—"
    if isinstance(x, float) and math.isinf(x):
        return "∞"
    return f"{x:.{nd}f}"


def _pct(p: float, nd: int = 1) -> str:
    if p is None or (isinstance(p, float) and math.isnan(p)):
        return "—"
    return f"{100 * p:.{nd}f}%"


def _pval(p: float) -> str:
    if p is None or (isinstance(p, float) and math.isnan(p)):
        return "—"
    return "<0.0001" if p < 0.0001 else f"{p:.4f}"


def _ci(lo: float, hi: float, nd: int = 3) -> str:
    return f"[{_f(lo, nd)}, {_f(hi, nd)}]"


class _Audit:
    """Collects audit-trail footnotes and hands back inline markers."""

    def __init__(self) -> None:
        self._notes: list[str] = []

    def mark(self, note: str) -> str:
        self._notes.append(note)
        return f"[a{len(self._notes)}]"

    def appendix(self) -> list[str]:
        if not self._notes:
            return []
        lines = ["## Audit trail", "",
                 "Each headline figure above cites a tag resolving here to its "
                 "computation and data source.", ""]
        lines += [f"- **[a{i + 1}]** {note}" for i, note in enumerate(self._notes)]
        return lines


# ---------------------------------------------------------------------------
# Section renderers
# ---------------------------------------------------------------------------

# Contrast-specific labels for the two distribution rows — the "pre" group differs:
# TMB compares arm A vs arm B; the Sway-marginal contrast compares the arm-B
# post-module baseline against the post-Sway pool.
_ROW_LABELS = {
    "tmb": ("arm A (pre-module)", "arm B (post-module)"),
    "sway-marginal": ("arm-B baseline (post-module)", "post-Sway"),
}


def _likert_table(dists: dict[str, dict[str, int]], contrast: str) -> list[str]:
    pre, post = dists["pre"], dists["post"]
    n_pre, n_post = sum(pre.values()), sum(post.values())
    pre_label, post_label = _ROW_LABELS[contrast]
    return [
        "| group | 1 | 2 | 3 | 4 | 5 | n |",
        "|---|---:|---:|---:|---:|---:|---:|",
        f"| pre — {pre_label} | {pre['1']} | {pre['2']} | {pre['3']} | {pre['4']} | {pre['5']} | {n_pre} |",
        f"| post — {post_label} | {post['1']} | {post['2']} | {post['3']} | {post['4']} | {post['5']} | {n_post} |",
    ]


def _render_h1(r: dict[str, Any], audit: _Audit) -> list[str]:
    w = r["welch"]
    s = r["sensitivity_exclude_zero"]
    b, po = r["baseline_distribution"], r["post_distribution"]
    m = audit.mark(f"Welch t on {r['item']} (0–100), arm A vs arm B completers; "
                   f"stats_primitives.welch_test; data {_Q_TMB}.")
    ms = audit.mark("H1 exact-0% sensitivity: Welch re-run excluding exact-0% "
                    "placements; comparisons.compare_h1.")
    out = [
        "### H1 — Expected peer agreement (0–100%) · TMB effect (predicted **decrease**)",
        "",
        "*No floor rule (§5.3): the test is reported at every baseline level.*",
        "",
        f"- Baseline (arm A): mean **{_f(b['mean'],2)}** (SD {_f(b['sd'],2)}), n={b['n']}; "
        f"median {_f(b['median'],1)}, IQR [{_f(b['p25'],1)}, {_f(b['p75'],1)}].",
        f"- Post (arm B): mean **{_f(po['mean'],2)}** (SD {_f(po['sd'],2)}), n={po['n']}.",
        f"- **Welch mean difference (post − pre): {_f(w['mean_diff'],2)}**, "
        f"95% CI {_ci(w['ci_low'], w['ci_high'], 2)}, p={_pval(w['p'])} {m}",
        "",
        f"- **Exact-0% sensitivity** {ms}: exact-0% rate arm A = {_pct(s['exact_zero_rate_pre'])}, "
        f"arm B = {_pct(s['exact_zero_rate_post'])} "
        f"({s['n_excluded_pre']} / {s['n_excluded_post']} excluded).",
    ]
    if s["welch"] is not None:
        sw = s["welch"]
        agree = "agrees with" if (sw["mean_diff"] < 0) == (w["mean_diff"] < 0) else "diverges from"
        out.append(
            f"  Sensitivity mean difference {_f(sw['mean_diff'],2)}, 95% CI "
            f"{_ci(sw['ci_low'], sw['ci_high'], 2)}, p={_pval(sw['p'])} — **{agree}** the primary."
        )
    out.append("")
    return out


def _render_engagement(r: dict[str, Any], audit: _Audit, *, source: str) -> list[str]:
    title_dir = "increase"
    head = (f"{r['hypothesis']} — {r['item'].replace('_', ' ')} (1–5) · "
            f"{'Sway marginal' if r['contrast'] == 'sway-marginal' else 'TMB'} effect "
            f"(predicted **{title_dir}**) · flag: **{r['flag']}**")
    out = [f"### {head}", ""]

    if r["flag"] == dr.CEILING:
        out += [f"*{r['ceiling_note']}*", ""]
    out += _likert_table(r["distributions"], r["contrast"]) + [""]

    tb = r["top_box_diff"]["top_box"]
    t2 = r["top_box_diff"]["top_2_box"]
    mtb = audit.mark(f"Top-box/top-2-box difference (post − pre) with 95% Newcombe CI "
                     f"on {r['item']}; stats_primitives.topbox_diff; data {source}. Descriptive, no test.")
    out += [
        f"- Baseline top-box: {_pct(r['baseline_top_box'])} "
        f"(ceiling threshold {_pct(dr.CEILING_THRESHOLD)}).",
        f"- Top-box difference: {_f(tb['diff'])} 95% CI {_ci(tb['ci_low'], tb['ci_high'])}; "
        f"top-2-box: {_f(t2['diff'])} 95% CI {_ci(t2['ci_low'], t2['ci_high'])} {mtb}",
    ]
    if r["flag"] == dr.OK:
        w, mw = r["welch"], r["mann_whitney"]
        mwe = audit.mark(f"Welch t on {r['item']}; stats_primitives.welch_test; data {source}.")
        mmw = audit.mark(f"Mann–Whitney U (two-sided) on {r['item']}; stats_primitives.mann_whitney; data {source}.")
        out += [
            f"- **Welch mean difference (post − pre): {_f(w['mean_diff'])}**, "
            f"95% CI {_ci(w['ci_low'], w['ci_high'])}, p={_pval(w['p'])} {mwe}",
            f"- Mann–Whitney U robustness: p={_pval(mw['p'])} {mmw}",
        ]
    else:
        out.append("- **No inferential test** (item saturated at baseline; §5.3).")
    out.append("")
    return out


def _render_sway_extra(r: dict[str, Any], audit: _Audit) -> list[str]:
    sw = r["sway"]
    inv = sw["arm_invariance"]
    decision = sw["pooling_decision"]
    mp = audit.mark("Arm-invariance check (Welch on the two post-Sway pools) + pooling "
                    "gate; sway.arm_invariance_check; data " + _Q_SWAY + ".")
    narrative = (
        f"pooled A+B (invariance p={_pval(inv['p'])}, gap={_f(inv['gap_in_sd'])} SD ≤ thresholds)"
        if decision == sway.POOL else
        f"**arm-B pool only** (invariance tripped: {', '.join(inv['triggered_by'])})"
    )
    out = [
        f"- Pooling decision: {narrative} {mp}",
        f"- Baseline (arm-B Sway-completers) n={sw['baseline_n']}; post-Sway n={sw['post_n']} "
        f"(pools {', '.join(sw['pools_used'])}); Sway completers={sw['n_sway_completers']}.",
    ]
    mde = sw["mde"]
    mm = audit.mark("Realized MDE (Cohen's d) for the two-sample comparison at α=0.05 "
                    "two-sided, 80% power; pipeline.realized_mde.")
    line = (f"- Realized MDE: d={_f(mde['d'])} (threshold d={_f(mde['threshold'],1)}) {mm}")
    out.append(line)
    # "Inconclusive, not null" only when a test ran, is non-significant, and MDE is large.
    if r["flag"] == dr.OK and mde["exceeds_threshold"] and r["welch"] and r["welch"]["p"] >= 0.05:
        out.append("  - **Inconclusive, not null**: with MDE above d=0.2 a non-significant "
                   "result cannot rule out a small marginal effect (§5.4).")
    return out


# ---------------------------------------------------------------------------
# Top-level render
# ---------------------------------------------------------------------------

def render_markdown(results: dict[str, Any], *, audit: bool = True) -> str:
    a = _Audit()
    meta = results["meta"]
    is_sim = meta["inapp_source"] == "simulate"
    title = f"# TMB 2026 Evaluation Report — cohort {meta['cohort']}"
    if is_sim:
        title += "  ⚠️ SIMULATED DATA"
    lines = _sim_banner(is_sim) + [
        title,
        "",
        f"*Source: **{meta['inapp_source']}** · in-app generated {meta['inapp_generated_at']} · "
        f"Sway generated {meta['sway_generated_at']}.*",
        "",
        "Confirmatory analyses per the pre-registration (H1–H5 + two registered "
        "gating checks). Ceiling-flagged engagement items report descriptive "
        "distributions only; H1 is always reported (no floor).",
        "",
        "## TMB (module) effects — arm A (pre) vs arm B (post), completers",
        "",
    ]
    lines += _render_h1(results["tmb"]["h1-agreement"], a)
    lines += _render_engagement(results["tmb"]["h2-comfort"], a, source=_Q_TMB)
    lines += _render_engagement(results["tmb"]["h3-seeking"], a, source=_Q_TMB)

    lines += ["## Sway marginal effects — post-module baseline vs pooled post-Sway", ""]
    for hid in ("h4-comfort-sway", "h5-seeking-sway"):
        r = results["sway"][hid]
        lines += _render_engagement(r, a, source=_Q_SWAY)
        # Splice the Sway-specific narrative in before the trailing blank line.
        lines = lines[:-1] + _render_sway_extra(r, a) + [""]

    lines += _render_gating(results, a)
    lines += _render_exploratory(results, a)

    if audit:
        lines += a.appendix()
    if is_sim:
        lines += ["", "---", "",
                  "> ⚠️ **Reminder — this report is built on SIMULATED data. "
                  "The figures above are fabricated and are NOT real evaluation results.**"]
    return "\n".join(lines).rstrip() + "\n"


def _sim_banner(is_sim: bool) -> list[str]:
    """A loud top-of-report banner for simulated-data runs, so a fixture report is
    never mistaken for real results. Real (`db-export`) runs render nothing here."""
    if not is_sim:
        return []
    return [
        "> # ⚠️ SIMULATED DATA — NOT REAL RESULTS",
        ">",
        "> This report was generated from **synthetic fixtures** to build and validate "
        "the analysis code. **Every figure below is fabricated.** Do **not** cite, "
        "circulate, or interpret any number here as an actual evaluation result. A real "
        "run is stamped `Source: db-export` and carries no such banner.",
        "",
    ]


def _render_exploratory(results: dict[str, Any], audit: _Audit) -> list[str]:
    expl = results.get("exploratory")
    if not expl:
        return []
    cov = expl["coverage"]
    mc = audit.mark("Gender-proxy coverage among completers; exploratory._coverage. "
                    "Coarse name-inferred proxy (§5.7), no confirmatory claim.")
    mm = audit.mark("Gender moderation: arm A→B Welch effect within each proxy stratum "
                    "and the difference-in-differences (F−M) interaction; exploratory._moderation.")
    out = [
        "## Exploratory (non-confirmatory)", "",
        "### Gender-proxy moderation of the TMB effect (H1–H3)", "",
        "*Coarse name-inferred gender proxy (§5.7): noisy, and differentially less "
        "accurate for unisex / non-Western names, so it partly stands in for "
        "name/culture. Suggestive only — **no confirmatory claim** — and because "
        "misclassification attenuates the interaction, a null here is not dispositive.*",
        "",
        f"- Proxy coverage: **{_pct(cov['classified_rate'])} classified** "
        f"(F={cov['counts']['F']}, M={cov['counts']['M']}), "
        f"unknown {_pct(cov['unknown_rate'])} of {cov['n_completers']} completers. {mc}",
        "",
        f"Effect is the arm A→B mean difference (post − pre) within each stratum; the "
        f"interaction is their difference (F − M) with a 95% CI and two-sided p. {mm}",
        "",
        "| hypothesis | effect (F) | effect (M) | interaction F−M (95% CI), p |",
        "|---|---|---|---|",
    ]
    for spec in ("h1-agreement", "h2-comfort", "h3-seeking"):
        r = expl["by_hypothesis"][spec]
        f, m, it = r["strata"]["F"], r["strata"]["M"], r["interaction"]
        f_cell = f"{_f(f['effect'])} (n={f['n_pre']}/{f['n_post']})" if f else "—"
        m_cell = f"{_f(m['effect'])} (n={m['n_pre']}/{m['n_post']})" if m else "—"
        it_cell = (f"{_f(it['diff_in_diff'])} {_ci(it['ci_low'], it['ci_high'])}, p={_pval(it['p'])}"
                   if it else "— (a stratum too small)")
        out.append(f"| {r['hypothesis']} {r['item'].replace('_', ' ')} | {f_cell} | {m_cell} | {it_cell} |")
    out.append("")
    return out


def _render_gating(results: dict[str, Any], audit: _Audit) -> list[str]:
    ch = results["attrition"]["check"]
    mc = audit.mark("Completion rate among starters, per arm; attrition.completion_by_arm; "
                    "data " + _Q_START + ".")
    out = [
        "## Registered gating checks", "",
        "### Completion-by-arm (gates the completers-only exclusion)",
        "",
        f"- Arm A: {_pct(ch['rates']['A'])} ({ch['by_arm']['A']['n_completers']}/{ch['by_arm']['A']['n_starters']}); "
        f"Arm B: {_pct(ch['rates']['B'])} ({ch['by_arm']['B']['n_completers']}/{ch['by_arm']['B']['n_starters']}); "
        f"difference (A−B) {_f(ch['diff_A_minus_B'])} {mc}",
        f"- Materially-lower trigger ({_pct(ch['threshold'])} abs): "
        f"**{'TRIPPED' if ch['triggered'] else 'not tripped'}**.",
        "",
    ]
    bounds = results["attrition"]["lee_bounds"]
    if ch["triggered"] and bounds:
        mb = audit.mark("Lee (2009) trimming bounds on the affected TMB contrasts, "
                        "trimming the over-selected arm; attrition.lee_bounds.")
        out += [
            f"Differential attrition detected → Lee (2009) bounds on the TMB effect "
            f"(post − pre); headline framed within the bounds {mb}:", "",
            "| hypothesis | point | Lee bounds | trim arm (q) |",
            "|---|---:|---|---|",
        ]
        for hid, b in bounds.items():
            if b is None:
                continue
            out.append(
                f"| {hid} | {_f(b['point_effect'])} | "
                f"[{_f(b['effect_lower'])}, {_f(b['effect_upper'])}] | "
                f"{b['trim_arm']} ({_f(b['q'])}) |"
            )
        out.append("")

    # Sway pooling summary (the arm-invariance check gates the H4/H5 pooling).
    out += ["### Sway arm-invariance / pooling (gates H4–H5)", ""]
    for hid in ("h4-comfort-sway", "h5-seeking-sway"):
        inv = results["sway"][hid]["sway"]["arm_invariance"]
        out.append(
            f"- {results['sway'][hid]['item'].replace('_', ' ')}: "
            f"p={_pval(inv['p'])}, gap={_f(inv['gap_in_sd'])} SD → "
            f"**{results['sway'][hid]['sway']['pooling_decision']}**."
        )
    out.append("")

    # Sway pool-integrity: completion ⇔ pool-inclusion contract (§5.6).
    integ = results["sway_integrity"]
    mi = audit.mark("Sway completion ⇔ pool-inclusion check: per-arm completer count "
                    "vs pool n (each item) + cross-item equality; sway.pool_integrity_check.")
    out += ["### Sway pool integrity (completion ⇔ pool-inclusion contract)", ""]
    if integ["ok"]:
        out.append(f"- ✓ Consistent: per arm the completer count matches each item's "
                   f"pool n (within {_pct(integ['tolerance'])} tolerance). {mi}")
    else:
        out.append(f"- ⚠ **Data-quality flag** — probable export/join error, resolve "
                   f"before trusting the pools {mi}:")
        out += [f"  - {m}" for m in integ["mismatches"]]
    out.append("")
    return out


# ---------------------------------------------------------------------------
# Convenience + CLI
# ---------------------------------------------------------------------------

def report_for_scenario(scenario: str, *, seed: int = 20260703) -> str:
    """Simulate a scenario and render its report (used for samples + golden tests)."""
    inapp, sway_obj = simulate.simulate(scenario, seed=seed)
    return render_markdown(pipeline.analyze(inapp, sway_obj))


def main() -> None:
    import argparse
    import os

    ap = argparse.ArgumentParser(description="Render the pre-registered report for a scenario.")
    ap.add_argument("scenario", choices=simulate.SCENARIO_NAMES + ("all",))
    ap.add_argument("--out-dir", default=None, help="write <scenario>.report.md here; else stdout")
    ap.add_argument("--latex", action="store_true",
                    help="also emit referenceable LaTeX (results.tex + tables + index) into --out-dir")
    ap.add_argument("--seed", type=int, default=20260703)
    args = ap.parse_args()

    names = simulate.SCENARIO_NAMES if args.scenario == "all" else (args.scenario,)
    for name in names:
        md = report_for_scenario(name, seed=args.seed)
        if args.out_dir:
            os.makedirs(args.out_dir, exist_ok=True)
            path = os.path.join(args.out_dir, f"{name}.report.md")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(md)
            print(f"{name}: wrote {path}")
            if args.latex:
                import latex
                inapp, sway_obj = simulate.simulate(name, seed=args.seed)
                for p in latex.write_latex(pipeline.analyze(inapp, sway_obj), args.out_dir, name):
                    print(f"{name}: wrote {p}")
        else:
            print(md)


if __name__ == "__main__":
    main()
