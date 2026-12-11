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
    ]
    if r.get("direction_supported") is False and w["p"] < dr.ALPHA:
        out.append(f"- ⚠ **Opposite direction**: observed **{r['observed_direction']}**, "
                   f"predicted **{r['predicted_direction']}** — a significant effect "
                   f"*against* H1, not support for it.")
    out += [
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

    # Full binned distribution (§5.3) — not just the 5-number summary above.
    mb = audit.mark("Decile-binned distribution of the 0–100 estimate, arm A vs arm B "
                    f"completers; comparisons._bin_percent; data {_Q_TMB}.")
    bb, pb = r["baseline_bins"], r["post_bins"]
    out += [
        "",
        f"- Full distribution (decile bins) {mb}:",
        "",
        "| bin (%) | baseline (arm A) | post (arm B) |",
        "|---|---:|---:|",
    ]
    out += [f"| {label} | {bb[label]} | {pb[label]} |" for label in bb]
    out.append("")
    return out


def _render_engagement(r: dict[str, Any], audit: _Audit, *, source: str) -> list[str]:
    title_dir = r["predicted_direction"]
    head = (f"{r['hypothesis']} — {r['item'].replace('_', ' ')} (1–5) · "
            f"{'Sway marginal' if r['contrast'] == 'sway-marginal' else 'TMB'} effect "
            f"(predicted **{title_dir}**) · flag: **{r['flag']}**")
    out = [f"### {head}", ""]

    # Provenance: the TMB contrast is entirely in-app; the Sway-marginal contrast is
    # MIXED — its baseline reads in-app arm-B data, only its post side is Sway pools.
    if r["contrast"] == "sway-marginal":
        prov = f"baseline in-app arm-B ({_Q_TMB}); post {source}"
    else:
        prov = f"data {source}"

    if r["flag"] == dr.CEILING:
        out += [f"*{r['ceiling_note']}*", ""]
    out += _likert_table(r["distributions"], r["contrast"]) + [""]

    tb = r["top_box_diff"]["top_box"]
    t2 = r["top_box_diff"]["top_2_box"]
    mtb = audit.mark(f"Top-box/top-2-box difference (post − pre) with 95% Newcombe CI "
                     f"on {r['item']}; stats_primitives.topbox_diff; {prov}. Descriptive, no test.")
    out += [
        f"- Baseline top-box: {_pct(r['baseline_top_box'])} "
        f"(ceiling threshold {_pct(dr.CEILING_THRESHOLD)}).",
        f"- Top-box difference: {_f(tb['diff'])} 95% CI {_ci(tb['ci_low'], tb['ci_high'])}; "
        f"top-2-box: {_f(t2['diff'])} 95% CI {_ci(t2['ci_low'], t2['ci_high'])} {mtb}",
    ]
    if r.get("integrity_failed"):
        out.append("- **Inferential test withheld** — the Sway pool-integrity check "
                   "failed materially (see gating); descriptive distributions only until "
                   "the discrepancy is resolved. If irreconcilable, H4/H5 are not "
                   "conducted (§5.6).")
    elif r["flag"] == dr.OK:
        w, mw = r["welch"], r["mann_whitney"]
        mwe = audit.mark(f"Welch t on {r['item']}; stats_primitives.welch_test; {prov}.")
        mmw = audit.mark(f"Mann–Whitney U (two-sided) on {r['item']}; stats_primitives.mann_whitney; {prov}.")
        out += [
            f"- Group means: baseline **{_f(w['mean_pre'],2)}** (SD {_f(w['sd_pre'],2)}), n={w['n_pre']}; "
            f"post **{_f(w['mean_post'],2)}** (SD {_f(w['sd_post'],2)}), n={w['n_post']}.",
            f"- **Welch mean difference (post − pre): {_f(w['mean_diff'])}**, "
            f"95% CI {_ci(w['ci_low'], w['ci_high'])}, p={_pval(w['p'])} {mwe}",
            f"- Mann–Whitney U robustness: p={_pval(mw['p'])} {mmw}",
        ]
        if r["robustness"] == "scaling_sensitive":
            out.append("- **Scaling-sensitive**: Welch significant but Mann–Whitney not "
                       "(p ≥ 0.05) → suggestive, not confirmatory (§5.1).")
        if not r["direction_supported"] and r["robustness"] != "not_significant":
            out.append(f"- ⚠ **Opposite direction**: observed **{r['observed_direction']}**, "
                       f"predicted **{r['predicted_direction']}** — a significant effect "
                       f"*against* the hypothesis, not support for it.")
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
        f"pooled A+B (invariance not tripped: p={_pval(inv['p'])} ≥ 0.10 and "
        f"gap={_f(inv['gap_in_sd'])} SD ≤ 0.1)"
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
    if r["flag"] == dr.OK and not r.get("integrity_failed") and mde["exceeds_threshold"] \
            and r["welch"] and r["welch"]["p"] >= dr.ALPHA:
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
    deferred = pipeline.is_sway_deferred(results)
    title = f"# TMB 2026 Evaluation Report — cohort {meta['cohort']}"
    if is_sim:
        title += "  ⚠️ SIMULATED DATA"
    sway_src = ("Sway: **deferred** (no Sway file supplied)" if deferred
                else f"Sway generated {meta['sway_generated_at']}")
    lines = _sim_banner(is_sim) + [
        title,
        "",
        f"*Source: **{meta['inapp_source']}** · in-app generated {meta['inapp_generated_at']} · "
        f"{sway_src}.*",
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
    if deferred:
        lines += _render_sway_deferred(results)
    else:
        for hid in ("h4-comfort-sway", "h5-seeking-sway"):
            r = results["sway"][hid]
            lines += _render_engagement(r, a, source=_Q_SWAY)
            # Splice the Sway-specific narrative in before the trailing blank line.
            lines = lines[:-1] + _render_sway_extra(r, a) + [""]

    lines += _render_gating(results, a)
    lines += _render_demographic_confirmatory(results, a)
    lines += _render_exploratory(results, a)

    if audit:
        lines += a.appendix()
    if is_sim:
        lines += ["", "---", "",
                  "> ⚠️ **Reminder — this report is built on SIMULATED data. "
                  "The figures above are fabricated and are NOT real evaluation results.**"]
    return "\n".join(lines).rstrip() + "\n"


def _render_sway_deferred(results: dict[str, Any]) -> list[str]:
    """H4/H5 placeholder for a run with no Sway file (see docs/DEVIATIONS.md,
    2026-12-11). Not a result: the hypotheses are pending, not null."""
    return [
        f"### H4 and H5: **Deferred: {results['sway']['reason']}**",
        "",
        "*No Sway return file was supplied to this run, so H4 and H5 and their "
        "gating checks (arm invariance / pooling, pool integrity, Sway-baseline "
        "integrity) were **not "
        "conducted**. This is a pending analysis, not a null result. They will be "
        "run once the Sway file arrives, on the frozen `v2026-freeze` code, "
        "unmodified (docs/DEVIATIONS.md, 2026-12-11).*",
        "",
    ]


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


# Item → (display label, difference decimals) for demographic group-difference tables.
_ITEM_LABEL = {
    "peer_agreement": ("expected peer agreement (0–100%)", 2),
    "in_class_comfort": ("in-class comfort (1–5)", 3),
    "out_of_class_seeking": ("out-of-class seeking (1–5)", 3),
    "satisfaction": ("satisfaction / recommend (1–5)", 3),
}

# Absence-of-demographics note reused by both conditional tiers.
_NO_DEMO_NOTE = (
    "no registrar demographic data released — the demographic tiers are **not "
    "conducted** (the primary H1–H5 analyses above are unaffected). The former "
    "name-inferred gender proxy has been retired."
)

# The registered rationale for dropping `arm × group` moderation, stated so the
# omission reads as a considered exclusion, not an oversight (§5.7 / Non-Goals).
_MODERATION_OMISSION_NOTE = (
    "*`arm × group` moderation (differential treatment effects) is **deliberately "
    "omitted** as underpowered: at a fixed enrollment N the interaction MDE (≈ 0.13 "
    "SD balanced, up to ≈ 0.19 SD on skewed axes) dwarfs the plausible differential "
    "(~0.05 SD) and the main-effect MDE (≈ 0.06 SD), additional cohorts cannot "
    "rescue it (N is ~fixed per year), and single-axis moderation is blind to "
    "intersectional effects while the full crossing explodes into hopeless cells. "
    "Every demographic look here is therefore a **main effect** (§5.7).*"
)


def _gd_diff_cell(gd: dict[str, Any], nd: int) -> str:
    """The difference cell for a group-difference row: suppressed marker, or the
    focal − reference difference with its 95% CI and p, plus a wrong-direction flag on
    a *significant* priored contrast whose observed sign contradicts the prediction."""
    if gd["suppressed"]:
        return f"— suppressed ({gd['suppressed_reason']})"
    w = gd["welch"]
    cell = f"{_f(gd['diff'], nd)} {_ci(w['ci_low'], w['ci_high'], nd)}, p={_pval(w['p'])}"
    if gd.get("direction_supported") is False and w["p"] < dr.ALPHA:
        cell += (f" ⚠ opposite direction (observed {gd['observed_direction']}, "
                 f"predicted {gd['predicted_direction']})")
    return cell


def _group_diff_table(gd_by_id: dict[str, Any], item: str) -> list[str]:
    """A booktabs-free Markdown table over the four registered group contrasts for
    one item. `gd_by_id` maps group id → `demographics.group_difference` result. A
    below-k=10 cell is suppressed *in full* — its size and mean are withheld, not just
    the test (§4.4/§5.1b/§6 disclosure floor)."""
    _, nd = _ITEM_LABEL[item]
    rows = [
        "| contrast | n (focal / ref) | mean (focal / ref) | difference focal − ref (95% CI), p |",
        "|---|---:|---|---|",
    ]
    for gid in ("sex", "urm", "intl", "firstgen"):
        gd = gd_by_id[gid]
        if gd["suppressed"]:
            n_cell, mean_cell = "<10 (suppressed)", "—"
        else:
            n_cell = f"{gd['n_focal']} / {gd['n_reference']}"
            mean_cell = f"{_f(gd['mean_focal'], nd)} / {_f(gd['mean_reference'], nd)}"
        rows.append(f"| {gd['label']} | {n_cell} | {mean_cell} | {_gd_diff_cell(gd, nd)} |")
    return rows


def _render_demographic_confirmatory(results: dict[str, Any], audit: _Audit) -> list[str]:
    """Conditional secondary-confirmatory tier: the additive ANCOVA (§5.1a) and the
    baseline group-difference hypotheses (§5). Renders a 'not conducted' note when
    the registrar demographics were not released."""
    demo = results.get("demographics")
    out = ["## Secondary confirmatory — demographic (conditional on registrar release)", ""]
    if not demo:
        return out + [f"*{_NO_DEMO_NOTE[0].upper() + _NO_DEMO_NOTE[1:]}*", ""]

    # §5.1a — additive covariate-adjusted ATE, with the unadjusted-on-subsample companion.
    ma = audit.mark("Additive ANCOVA (outcome ~ arm + sex + race5 + intl + first_gen; "
                    "OLS, HC1 robust SEs); arm coefficient = adjusted ATE (B − A), beside "
                    "the unadjusted Welch on the same complete-case subsample; "
                    "demographics.additive_ancova. Secondary confirmatory, conditional (§5.1a).")
    out += [
        "### §5.1a — Covariate-adjusted ATE (additive ANCOVA) + unadjusted companion", "",
        "*Additive model `outcome ~ arm + sex + race5 + intl + first_gen` (OLS, "
        "HC-robust SEs); the arm coefficient is the adjusted module effect (B − A), "
        "reported beside the unadjusted two-sample estimate on the **same** "
        "complete-case subsample. **Additive by design** — main effects only, no "
        "`arm × group` interaction. Same directional claim as the primary; "
        f"precision/robustness, not a replacement, reported regardless of result. {ma}*", "",
        "| hypothesis | n (A / B) | adjusted ATE (95% CI), p | unadjusted, same subsample (95% CI), p |",
        "|---|---:|---|---|",
    ]
    for hid, hyp, item in (("h1-agreement", "H1", "peer_agreement"),
                           ("h2-comfort", "H2", "in_class_comfort"),
                           ("h3-seeking", "H3", "out_of_class_seeking")):
        a = demo["ancova"][hid]
        label, nd = _ITEM_LABEL[item]
        if not a.get("conducted"):
            reason = ("ceiling — test suppressed in the primary (§5.3)"
                      if a.get("reason") == "ceiling" else f"not conducted ({a.get('reason')})")
            out.append(f"| {hyp} {label} | — | {reason} | — |")
            continue
        adj, un = a["adjusted"], a["unadjusted_subsample"]
        adj_cell = f"{_f(adj['coef'], nd)} {_ci(adj['ci_low'], adj['ci_high'], nd)}, p={_pval(adj['p'])}"
        if a.get("direction_supported") is False and adj["p"] < dr.ALPHA:
            adj_cell += (f" ⚠ opposite direction (observed {a['observed_direction']}, "
                         f"predicted {a['predicted_direction']})")
        out.append(
            f"| {hyp} {label} | {a['n_A']} / {a['n_B']} | {adj_cell} | "
            f"{_f(un['mean_diff'], nd)} {_ci(un['ci_low'], un['ci_high'], nd)}, p={_pval(un['p'])} |"
        )
    out.append("")

    # Baseline hypotheses (§5) — in-class comfort at baseline (arm A completers).
    mb = audit.mark("Baseline group-difference contrasts on in-class comfort among arm-A "
                    "completers (estimand: untreated baseline); focal − reference Welch "
                    "mean difference; demographics.group_difference. Secondary confirmatory, "
                    "conditional; k=10 small-cell suppression (§5 / §6).")
    label, _ = _ITEM_LABEL[demo["baseline_item"]]
    out += [
        f"### Baseline hypotheses — {label} at baseline (arm A completers)", "",
        "*Directional main-effect claim (conditional): women / URM / international / "
        "first-generation students start with **lower** baseline in-class comfort "
        "(estimand: arm A, untreated). Difference is focal − reference; a group cell "
        f"below k=10 is suppressed. {mb}*", "",
    ]
    out += _group_diff_table(demo["baseline"], demo["baseline_item"])
    out.append("")
    return out


def _render_exploratory(results: dict[str, Any], audit: _Audit) -> list[str]:
    expl = results.get("exploratory")
    out = ["## Exploratory (non-confirmatory)", ""]
    if not expl or not expl.get("available"):
        return out + [
            f"*Exploratory demographic looks: {_NO_DEMO_NOTE}*", "",
            _MODERATION_OMISSION_NOTE, "",
        ]

    cov = expl["coverage"]
    mc = audit.mark("Per-field demographic coverage among completers (complete-case "
                    "denominators) + k-anon-suppressed race5 breakdown; demographics.coverage. "
                    "Conditional, non-confirmatory (§5.7).")
    fields = cov["fields"]
    race_bits = ", ".join(
        f"{r} {c if c is not None else '<10 (suppressed)'}" for r, c in cov["race5_counts"].items()
    )
    out += [
        "*Conditional on the registrar demographic release; **main-effect group "
        "contrasts only**, no confirmatory claim. The name-inferred gender proxy has "
        "been retired.*", "",
        "### Demographic coverage (completers)", "",
        f"- Among **{cov['n_completers']}** completers: sex "
        f"{_pct(fields['sex']['coverage_rate'])}, race {_pct(fields['race5']['coverage_rate'])}, "
        f"international {_pct(fields['intl']['coverage_rate'])}, first-gen "
        f"{_pct(fields['first_gen']['coverage_rate'])} coverage. {mc}",
        f"- race5 (completers): {race_bits}.",
        "",
    ]

    # Satisfaction ("recommend") by group — both arms.
    ms = audit.mark("Differential satisfaction ('recommend') by demographic group "
                    "(both arms); focal − reference Welch mean difference; "
                    "demographics.group_difference. Exploratory, non-confirmatory (§5.7).")
    out += [
        f"### Satisfaction (\"recommend\") by group {ms}", "",
        "*Powered group-level difference, no strong prior; non-confirmatory.*", "",
    ]
    out += _group_diff_table(expl["satisfaction_by_group"], "satisfaction")
    out.append("")

    # Baseline (arm A) on the other two constructs.
    mo = audit.mark("Baseline (arm-A completer) group differences on the two "
                    "non-confirmatory constructs (expected peer agreement, out-of-class "
                    "seeking); demographics.group_difference. Exploratory (§5.7).")
    out += [
        f"### Baseline differences — other constructs (arm A completers) {mo}", "",
        "*The in-class-comfort baseline is the confirmatory claim (above); these two "
        "constructs are its exploratory companions.*", "",
    ]
    for item in ("peer_agreement", "out_of_class_seeking"):
        label, _ = _ITEM_LABEL[item]
        out += [f"**{label}**", ""]
        out += _group_diff_table(expl["baseline_other"][item], item)
        out.append("")

    out += [_MODERATION_OMISSION_NOTE, ""]
    return out


_ATTRITION_STATUS_LABEL = {
    "attrition_bounded": "TRIPPED (arm A lower → Lee bounds)",
    "monotonicity_violated": "TRIPPED (arm B lower → monotonicity violated)",
    "clean": "not tripped",
}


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
        f"difference (A−B) {_f(ch['diff_A_minus_B'] * 100, 1)} pp {mc}",
        f"- Material-gap trigger ({_pct(ch['threshold'])} abs): "
        f"**{_ATTRITION_STATUS_LABEL.get(ch['status'], ch['status'])}**.",
        "",
    ]
    bounds = results["attrition"]["lee_bounds"]
    if ch["monotonicity_violated"]:
        out += [
            "⚠ **Monotonicity violated** — arm B completes materially below arm A, the "
            "reverse of the registered direction. Lee bounds are **not** applied (they are "
            "valid only under the registered monotonicity). The affected TMB contrasts "
            "(H1–H3) are flagged **not cleanly identified**; their point estimates are "
            "caveated pending investigation for a data/pipeline error.",
            "",
        ]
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

    # In-app item integrity: forced-response completers should have no missing items
    # (§5.6). Any shortfall is a probable extraction/join bug, not nonresponse (FB-4).
    iac = results["inapp_integrity"]
    ma = audit.mark("In-app completer vs non-null count, per arm × item; forced-response "
                    "means 0 expected; pipeline.inapp_integrity_check.")
    out += ["### In-app item integrity (forced-response completeness)", ""]
    if iac["ok"]:
        out.append(f"- ✓ No item-level missingness among completers (as expected — items "
                   f"are forced-response). {ma}")
    else:
        out.append(f"- ⚠ **Data-quality flag** — item-level missingness among completers is "
                   f"structurally impossible; probable extraction/join bug, recover from source "
                   f"and re-run the same analysis (§5.6) {ma}:")
        out += [f"  - {m}" for m in iac["shortfalls"]]
    out.append("")

    if pipeline.is_sway_deferred(results):
        out += [
            "### Sway gating checks (gate H4/H5)", "",
            f"- **Deferred: {results['sway']['reason']}.** Arm invariance / pooling, pool "
            "integrity and Sway-baseline integrity were not run (see H4 and H5 above).",
            "",
        ]
        return out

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
    out += ["### Sway pool integrity (gates H4–H5; completion ⇔ pool-inclusion contract)", ""]
    if integ["ok"]:
        out.append(f"- ✓ Consistent: per arm the completer count matches each item's "
                   f"pool n (tolerance max({_pct(integ['tolerance'])}, {integ['abs_floor']} record)). {mi}")
    else:
        out.append(f"- ⚠ **Material discrepancy — H4/H5 inference suppressed.** Probable "
                   f"export/join error; rule out our side first (join key / arm metadata sent "
                   f"to Sway / arm mapping) — only the cross-item pool-n equality is purely "
                   f"Sway-side. Resolve and rerun; if irreconcilable, H4/H5 are not conducted "
                   f"(descriptive-only) {mi}:")
        out += [f"  - {m}" for m in integ["mismatches"]]
    out.append("")

    # Sway-baseline integrity: arm-B Sway-completers' in-app items are forced-response,
    # so a NULL among them is a probable join/extraction bug, not nonresponse (FB-4).
    sbi = results["sway_baseline_integrity"]
    mb = audit.mark("Sway-baseline (arm-B ∩ Sway-completer) non-null vs eligible count, "
                    "per item; sway.sway_baseline_integrity.")
    out += ["### Sway-baseline integrity (arm-B in-app join)", ""]
    if sbi["ok"]:
        out.append(f"- ✓ No item-level missingness among the {sbi['n_eligible']} baseline "
                   f"completers (forced-response). {mb}")
    else:
        out.append(f"- ⚠ **Data-quality flag** — missing baseline items are structurally "
                   f"impossible; probable join/extraction bug {mb}:")
        out += [f"  - {m}" for m in sbi["shortfalls"]]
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
