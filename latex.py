"""LaTeX emitter — turn a `pipeline.analyze` result into referenceable LaTeX so a
manuscript never hard-codes a number.

Three artifacts, all off the same `results` object as the Markdown report:

- `<stem>.results.tex`      — a flat set of `\\newcommand` macros (one per reportable
                              figure). `\\input` it and reference e.g. `\\tmbHoneDiff`.
- `<stem>.results-tables.tex` — ready-to-`\\input` `booktabs` tables (needs the
                              `booktabs` package).
- `<stem>.results-macros.md`  — a human-readable index of every macro + meaning.

**Stability contract:** the *set of macro names* is identical for every run and
scenario (a manuscript references fixed names). Values that don't apply on a given
run — a suppressed test on a ceiling item, Lee bounds when attrition didn't trip —
render the placeholder `--`, never a missing macro. So `\\input{results.tex}` always
resolves.

**Simulated-data guard:** `\\tmbSimulated` is `true`/`false` and the header comment
shouts it, so a draft can gate a "SIMULATED — DO NOT SUBMIT" watermark and fabricated
numbers can't quietly reach a submission.

Macro names are pure letters (LaTeX forbids digits/underscores in names): hypotheses
are `Hone`..`Hfive`; quantities are suffixes (`Diff`, `CIlow`, `P`, `MWp`, `Flag`, …).
"""

from __future__ import annotations

import math
from typing import Any

PLACEHOLDER = "--"

# results id -> pure-letter macro infix.
_HYP = {
    "h1-agreement": "Hone",
    "h2-comfort": "Htwo",
    "h3-seeking": "Hthree",
    "h4-comfort-sway": "Hfour",
    "h5-seeking-sway": "Hfive",
}


# ---------------------------------------------------------------------------
# Formatters (LaTeX-safe strings)
# ---------------------------------------------------------------------------

def _num(x: Any, nd: int = 3) -> str:
    if x is None or (isinstance(x, float) and (math.isnan(x) or math.isinf(x))):
        return PLACEHOLDER
    return f"{x:.{nd}f}"


def _pval(p: Any) -> str:
    if p is None or (isinstance(p, float) and math.isnan(p)):
        return PLACEHOLDER
    return "<0.0001" if p < 0.0001 else f"{p:.4f}"


def _pct(x: Any, nd: int = 1) -> str:
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return PLACEHOLDER
    return f"{100 * x:.{nd}f}"


def _boolstr(b: bool) -> str:
    return "true" if b else "false"


# ---------------------------------------------------------------------------
# Macro table (single source for the .tex and the index)
# ---------------------------------------------------------------------------

class _Macros:
    def __init__(self) -> None:
        self.rows: list[tuple[str, str, str, str]] = []  # (group, name, value, desc)

    def add(self, group: str, name: str, value: str, desc: str) -> None:
        self.rows.append((group, "tmb" + name, value, desc))


def build_macros(results: dict[str, Any]) -> _Macros:
    m = _Macros()
    meta = results["meta"]
    is_sim = meta["inapp_source"] == "simulate"
    m.add("Run", "Source", meta["inapp_source"], "Data source (simulate | db-export)")
    m.add("Run", "Simulated", _boolstr(is_sim), "true if built on simulated fixtures — gate a watermark")
    m.add("Run", "Cohort", str(meta["cohort"]), "Cohort year")

    # H1 — peer agreement (TMB).
    r = results["tmb"]["h1-agreement"]
    w, s = r["welch"], r["sensitivity_exclude_zero"]
    m.add("H1", "HoneDiff", _num(w["mean_diff"], 2), "H1 mean difference (post − pre), 0–100 pts")
    m.add("H1", "HoneCIlow", _num(w["ci_low"], 2), "H1 95% CI lower")
    m.add("H1", "HoneCIhigh", _num(w["ci_high"], 2), "H1 95% CI upper")
    m.add("H1", "HoneP", _pval(w["p"]), "H1 Welch two-sided p")
    m.add("H1", "HoneNpre", str(w["n_pre"]), "H1 n, arm A completers")
    m.add("H1", "HoneNpost", str(w["n_post"]), "H1 n, arm B completers")
    m.add("H1", "HoneMeanPre", _num(w["mean_pre"], 2), "H1 arm-A baseline mean")
    m.add("H1", "HoneMeanPost", _num(w["mean_post"], 2), "H1 arm-B post mean")
    m.add("H1", "HoneSensDiff", _num(s["welch"]["mean_diff"] if s["welch"] else None, 2),
          "H1 exact-0% sensitivity mean difference")
    m.add("H1", "HoneSensP", _pval(s["welch"]["p"] if s["welch"] else None), "H1 sensitivity p")
    m.add("H1", "HoneZeroPctPre", _pct(s["exact_zero_rate_pre"]), "H1 exact-0% rate, arm A (%)")
    m.add("H1", "HoneZeroPctPost", _pct(s["exact_zero_rate_post"]), "H1 exact-0% rate, arm B (%)")

    # H2–H5 — engagement (TMB then Sway) share the same quantity set.
    for gid, rid in (("H2", "h2-comfort"), ("H3", "h3-seeking"),
                     ("H4", "h4-comfort-sway"), ("H5", "h5-seeking-sway")):
        r = results["tmb"].get(rid) or results["sway"].get(rid)
        inf = _HYP[rid]
        w, mw = r["welch"], r["mann_whitney"]
        m.add(gid, f"{inf}Flag", r["flag"], f"{gid} decision-rule flag (ok | ceiling)")
        m.add(gid, f"{inf}Diff", _num(w["mean_diff"]) if w else PLACEHOLDER,
              f"{gid} mean difference (post − pre); -- if ceiling")
        m.add(gid, f"{inf}CIlow", _num(w["ci_low"]) if w else PLACEHOLDER, f"{gid} 95% CI lower")
        m.add(gid, f"{inf}CIhigh", _num(w["ci_high"]) if w else PLACEHOLDER, f"{gid} 95% CI upper")
        m.add(gid, f"{inf}P", _pval(w["p"]) if w else PLACEHOLDER, f"{gid} Welch p; -- if ceiling")
        m.add(gid, f"{inf}MWp", _pval(mw["p"]) if mw else PLACEHOLDER, f"{gid} Mann–Whitney p; -- if ceiling")
        m.add(gid, f"{inf}TopBoxDiff", _num(r["top_box_diff"]["top_box"]["diff"]),
              f"{gid} top-box proportion difference (post − pre)")
        m.add(gid, f"{inf}TopBoxCIlow", _num(r["top_box_diff"]["top_box"]["ci_low"]), f"{gid} top-box CI lower")
        m.add(gid, f"{inf}TopBoxCIhigh", _num(r["top_box_diff"]["top_box"]["ci_high"]), f"{gid} top-box CI upper")
        m.add(gid, f"{inf}BaselineTopBox", _pct(r["baseline_top_box"]), f"{gid} baseline top-box (%)")
        if "sway" in r:  # H4/H5 extras
            sw = r["sway"]
            m.add(gid, f"{inf}Pooling", sw["pooling_decision"], f"{gid} Sway pooling decision")
            m.add(gid, f"{inf}BaselineN", str(sw["baseline_n"]), f"{gid} arm-B Sway-completer baseline n")
            m.add(gid, f"{inf}PostN", str(sw["post_n"]), f"{gid} post-Sway pool n")
            m.add(gid, f"{inf}MDE", _num(sw["mde"]["d"]), f"{gid} realized MDE (Cohen's d)")

    # Gating — completion / attrition.
    ch = results["attrition"]["check"]
    m.add("Gating", "ComplRateA", _pct(ch["rates"]["A"]), "Completion rate among arm-A starters (%)")
    m.add("Gating", "ComplRateB", _pct(ch["rates"]["B"]), "Completion rate among arm-B starters (%)")
    m.add("Gating", "ComplDiff", _pct(ch["diff_A_minus_B"]), "Completion-rate difference A − B (pp)")
    m.add("Gating", "ComplTripped", _boolstr(ch["triggered"]), "true if differential-attrition trigger tripped")
    bounds = results["attrition"]["lee_bounds"]
    for gid, rid in (("H1", "h1-agreement"), ("H2", "h2-comfort"), ("H3", "h3-seeking")):
        b = bounds.get(rid)
        m.add("Gating", f"{_HYP[rid]}LeeLow", _num(b["effect_lower"]) if b else PLACEHOLDER,
              f"{gid} Lee-bounds lower (-- unless attrition tripped)")
        m.add("Gating", f"{_HYP[rid]}LeeHigh", _num(b["effect_upper"]) if b else PLACEHOLDER,
              f"{gid} Lee-bounds upper (-- unless attrition tripped)")
    m.add("Gating", "SwayIntegrityOK", _boolstr(results["sway_integrity"]["ok"]),
          "true if the Sway completion ⇔ pool-inclusion check passed")

    # Exploratory (non-confirmatory) — gender moderation.
    expl = results["exploratory"]
    m.add("Exploratory", "GenderCoverage", _pct(expl["coverage"]["classified_rate"]),
          "Gender-proxy classified rate among completers (%)")
    for gid, rid in (("H1", "h1-agreement"), ("H2", "h2-comfort"), ("H3", "h3-seeking")):
        it = expl["by_hypothesis"][rid]["interaction"]
        m.add("Exploratory", f"{_HYP[rid]}GxDiff", _num(it["diff_in_diff"]) if it else PLACEHOLDER,
              f"{gid} gender interaction (F − M) difference-in-differences")
        m.add("Exploratory", f"{_HYP[rid]}GxP", _pval(it["p"]) if it else PLACEHOLDER, f"{gid} gender interaction p")
    return m


# ---------------------------------------------------------------------------
# Renderers
# ---------------------------------------------------------------------------

def _header(results: dict[str, Any]) -> list[str]:
    meta = results["meta"]
    is_sim = meta["inapp_source"] == "simulate"
    out = [
        "% TMB 2026 evaluation results — AUTO-GENERATED by analytics/2026-eval/latex.py.",
        "% Do not edit by hand; regenerate from the pipeline.",
        f"% Source: {meta['inapp_source']} · cohort {meta['cohort']} · "
        f"in-app generated {meta['inapp_generated_at']}.",
    ]
    if is_sim:
        out += [
            "% ============================================================",
            "% !!! SIMULATED DATA — NOT REAL RESULTS. \\tmbSimulated is true. !!!",
            "% Every value here is fabricated; do not submit.",
            "% ============================================================",
        ]
    return out


def render_macros(results: dict[str, Any]) -> str:
    m = build_macros(results)
    lines = _header(results) + [""]
    group = None
    for g, name, value, _desc in m.rows:
        if g != group:
            lines.append(f"% --- {g} ---")
            group = g
        lines.append(f"\\newcommand{{\\{name}}}{{{value}}}")
    return "\n".join(lines) + "\n"


def render_index(results: dict[str, Any]) -> str:
    m = build_macros(results)
    meta = results["meta"]
    lines = [
        f"# Result macros — cohort {meta['cohort']} ({meta['inapp_source']})",
        "",
        "Auto-generated index of `results.tex`. `\\input{results.tex}` then reference any macro.",
        "The macro *set* is identical across runs; inapplicable values render `--`.",
        "",
        "| macro | value | meaning |",
        "|---|---|---|",
    ]
    lines += [f"| `\\{name}` | `{value}` | {desc} |" for _g, name, value, desc in m.rows]
    return "\n".join(lines) + "\n"


def _sim_caption(results: dict[str, Any]) -> str:
    return " \\textbf{SIMULATED DATA --- not real results.}" if results["meta"]["inapp_source"] == "simulate" else ""


def render_tables(results: dict[str, Any]) -> str:
    """Two `booktabs` tables: the H1–H5 confirmatory results and the exploratory
    gender moderation. Numbers are literal so the tables `\\input` standalone."""
    def cell_num(x, nd=3):
        return _num(x, nd)

    lines = _header(results)
    lines += [
        "% Requires \\usepackage{booktabs} (and math mode for the CI/p columns).",
        "",
        "\\begin{table}[htbp]",
        "  \\centering",
        f"  \\caption{{TMB 2026 evaluation --- confirmatory results (H1--H5).{_sim_caption(results)}}}",
        "  \\label{tab:tmb-confirmatory}",
        "  \\begin{tabular}{llrlll}",
        "    \\toprule",
        "    Hypothesis & Item & Effect & 95\\% CI & $p$ & Note \\\\",
        "    \\midrule",
    ]
    labels = {
        "h1-agreement": ("H1", "Expected peer agreement", "no floor"),
        "h2-comfort": ("H2", "In-class comfort", None),
        "h3-seeking": ("H3", "Out-of-class seeking", None),
        "h4-comfort-sway": ("H4", "In-class comfort (Sway)", None),
        "h5-seeking-sway": ("H5", "Out-of-class seeking (Sway)", None),
    }
    for rid, (hyp, item, note) in labels.items():
        r = results["tmb"].get(rid) or results["sway"].get(rid)
        w = r["welch"]
        eff = cell_num(w["mean_diff"], 2 if rid == "h1-agreement" else 3) if w else PLACEHOLDER
        ci = f"$[{cell_num(w['ci_low'], 2)}, {cell_num(w['ci_high'], 2)}]$" if w else PLACEHOLDER
        p = f"${_pval(w['p'])}$" if w else PLACEHOLDER
        if note is None:
            if r["flag"] == "ceiling":
                note = "ceiling; test suppressed"
            elif "sway" in r:
                note = r["sway"]["pooling_decision"]
            else:
                note = ""
        lines.append(f"    {hyp} & {item} & {eff} & {ci} & {p} & {note} \\\\")
    lines += ["    \\bottomrule", "  \\end{tabular}", "\\end{table}", ""]

    # Exploratory gender-moderation table.
    lines += [
        "\\begin{table}[htbp]",
        "  \\centering",
        f"  \\caption{{Exploratory (non-confirmatory): gender-proxy moderation of the module "
        f"effect.{_sim_caption(results)}}}",
        "  \\label{tab:tmb-gender}",
        "  \\begin{tabular}{lrrrl}",
        "    \\toprule",
        "    Hypothesis & Effect (F) & Effect (M) & Interaction (F$-$M) & $p$ \\\\",
        "    \\midrule",
    ]
    for rid, hyp in (("h1-agreement", "H1"), ("h2-comfort", "H2"), ("h3-seeking", "H3")):
        r = results["exploratory"]["by_hypothesis"][rid]
        f, mm, it = r["strata"]["F"], r["strata"]["M"], r["interaction"]
        fc = cell_num(f["effect"]) if f else PLACEHOLDER
        mc = cell_num(mm["effect"]) if mm else PLACEHOLDER
        ic = f"${cell_num(it['diff_in_diff'])}$" if it else PLACEHOLDER
        pc = f"${_pval(it['p'])}$" if it else PLACEHOLDER
        lines.append(f"    {hyp} & {fc} & {mc} & {ic} & {pc} \\\\")
    lines += ["    \\bottomrule", "  \\end{tabular}", "\\end{table}"]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------------------
# Write + CLI
# ---------------------------------------------------------------------------

def write_latex(results: dict[str, Any], out_dir: str, stem: str) -> list[str]:
    import os
    os.makedirs(out_dir, exist_ok=True)
    written = []
    for suffix, text in (
        (f"{stem}.results.tex", render_macros(results)),
        (f"{stem}.results-tables.tex", render_tables(results)),
        (f"{stem}.results-macros.md", render_index(results)),
    ):
        path = os.path.join(out_dir, suffix)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        written.append(path)
    return written


def main() -> None:
    import argparse
    import pipeline
    import simulate

    ap = argparse.ArgumentParser(description="Emit referenceable LaTeX from a scenario's results.")
    ap.add_argument("scenario", choices=simulate.SCENARIO_NAMES + ("all",))
    ap.add_argument("--out-dir", default="latex")
    ap.add_argument("--seed", type=int, default=20260703)
    args = ap.parse_args()
    names = simulate.SCENARIO_NAMES if args.scenario == "all" else (args.scenario,)
    for name in names:
        inapp, sway_obj = simulate.simulate(name, seed=args.seed)
        paths = write_latex(pipeline.analyze(inapp, sway_obj), args.out_dir, name)
        print(f"{name}: wrote {', '.join(paths)}")


if __name__ == "__main__":
    main()
