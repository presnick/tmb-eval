"""Confirmatory comparisons (pre-registration §1.4, §5).

This batch implements the three **TMB** contrasts — arm A (pre-module) vs arm B
(post-module), completers only:

- **H1 `h1-agreement`** — expected peer agreement (0–100%): Welch t + 95% CI,
  **no floor rule** (always reported), plus the pre-registered **exact-0%
  sensitivity** re-run and per-arm exact-0% rate.
- **H2 `h2-comfort`, H3 `h3-seeking`** — engagement items (1–5 Likert): the
  **ceiling rule** (baseline arm-A top-box ≥ 0.60 → `ceiling`, descriptive-only);
  otherwise the full Welch t + Mann–Whitney U + top-box/top-2-box CI.

The H4/H5 Sway-marginal contrasts reuse the same engagement machinery against a
different baseline/post pair and live in `sway.py` (Batch 2).

Every result is a plain dict, ready for `report.py` and the audit trail. All
inputs are the validated canonical `inapp-eval-1` object — never DB rows.
"""

from __future__ import annotations

from typing import Any

import numpy as np

import canonical
import decision_rule
import demographics
import stats_primitives as sp

# Hypothesis registry for the TMB contrasts.
TMB_HYPOTHESES = (
    {"id": "h1-agreement", "hypothesis": "H1", "item": canonical.PEER_ITEM,
     "scale": "percent", "predicted_direction": "decrease"},
    {"id": "h2-comfort", "hypothesis": "H2", "item": "in_class_comfort",
     "scale": "likert", "predicted_direction": "increase"},
    {"id": "h3-seeking", "hypothesis": "H3", "item": "out_of_class_seeking",
     "scale": "likert", "predicted_direction": "increase"},
)

# In-class comfort is the registered baseline-hypothesis item (§5): the confirmatory
# directional claim that women / URM / international / first-gen students start with
# lower baseline comfort (estimand: arm A completers).
BASELINE_ITEM = "in_class_comfort"


# ---------------------------------------------------------------------------
# Extraction (canonical inapp -> per-arm completer response arrays)
# ---------------------------------------------------------------------------

def completer_values(inapp: dict[str, Any], arm: str, item: str) -> list[int]:
    """Non-null responses for `item` among completers in `arm`.

    Completers-only is the pre-registered restriction (§5.5); the analysis is
    **complete-case** (§5.6). In-app items are forced-response, so among completers a
    None is structurally impossible — any occurrence is a bug (wrong extraction key /
    join drop / persistence failure), not benign nonresponse, and
    `pipeline.inapp_integrity_check` reports it prominently. Here we drop the None so
    complete-case is exact; the drop is not "defensive" — the integrity check, not a
    silent filter, is what makes a defect visible.
    """
    return [
        p["responses"][item]
        for p in inapp["participants"]
        if p["arm"] == arm and p["completed"] and p["responses"][item] is not None
    ]


def _likert_counts(values: list[int]) -> dict[str, int]:
    """Counts at each Likert point 1..5 (report-friendly distribution)."""
    counts = {k: 0 for k in canonical.LIKERT_KEYS}
    for v in values:
        counts[str(v)] += 1
    return counts


_PERCENT_BIN_LABELS = (
    "0–9", "10–19", "20–29", "30–39", "40–49",
    "50–59", "60–69", "70–79", "80–89", "90–100",
)


def _bin_percent(values: list[int]) -> dict[str, int]:
    """Decile-bin 0–100 estimates for a full distribution table (§5.3 / H1). The last
    bin is closed on the right so an exact 100 lands in 90–100."""
    counts = {label: 0 for label in _PERCENT_BIN_LABELS}
    for v in values:
        counts[_PERCENT_BIN_LABELS[min(int(v) // 10, 9)]] += 1
    return counts


def _describe_continuous(values: list[int]) -> dict[str, float]:
    arr = np.asarray(values, dtype=float)
    return {
        "n": int(arr.size),
        "mean": float(arr.mean()),
        "sd": float(arr.std(ddof=1)) if arr.size > 1 else float("nan"),
        "min": float(arr.min()),
        "p25": float(np.percentile(arr, 25)),
        "median": float(np.percentile(arr, 50)),
        "p75": float(np.percentile(arr, 75)),
        "max": float(arr.max()),
    }


# ---------------------------------------------------------------------------
# H1 — percentage item, no floor + exact-0% sensitivity
# ---------------------------------------------------------------------------

def compare_h1(inapp: dict[str, Any]) -> dict[str, Any]:
    pre = completer_values(inapp, "A", canonical.PEER_ITEM)
    post = completer_values(inapp, "B", canonical.PEER_ITEM)

    welch = sp.welch_test(pre, post)
    # Direction annotation (H1 predicts a *decrease*): a significant wrong-direction
    # effect must not read like a supportive one — the same guard H2–H5 carry.
    observed_direction = (
        "increase" if welch["mean_diff"] > 0 else "decrease" if welch["mean_diff"] < 0 else "none"
    )

    # Exact-0% sensitivity: re-run excluding literal 0% placements in both arms,
    # and report each arm's exact-0% rate (§5.3).
    pre_nz = [v for v in pre if v != 0]
    post_nz = [v for v in post if v != 0]
    sensitivity: dict[str, Any] = {
        "exact_zero_rate_pre": (sum(1 for v in pre if v == 0) / len(pre)) if pre else float("nan"),
        "exact_zero_rate_post": (sum(1 for v in post if v == 0) / len(post)) if post else float("nan"),
        "n_excluded_pre": sum(1 for v in pre if v == 0),
        "n_excluded_post": sum(1 for v in post if v == 0),
        "welch": sp.welch_test(pre_nz, post_nz) if pre_nz and post_nz else None,
    }

    return {
        "id": "h1-agreement",
        "hypothesis": "H1",
        "item": canonical.PEER_ITEM,
        "scale": "percent",
        "contrast": "tmb",
        "predicted_direction": "decrease",
        "observed_direction": observed_direction,
        "direction_supported": observed_direction == "decrease",
        "flag": decision_rule.OK,  # no floor rule — always reported
        "flag_reason": "no floor rule for a 0–100% estimate (§5.3)",
        "baseline_distribution": _describe_continuous(pre),
        "post_distribution": _describe_continuous(post),
        # Full binned distribution (§5.3 "full distribution", not just the summary).
        "baseline_bins": _bin_percent(pre),
        "post_bins": _bin_percent(post),
        "welch": welch,
        "sensitivity_exclude_zero": sensitivity,
    }


# ---------------------------------------------------------------------------
# H2/H3 (and, reused by sway.py, H4/H5) — engagement items, ceiling rule
# ---------------------------------------------------------------------------

def compare_engagement(
    pre: list[int],
    post: list[int],
    *,
    hid: str,
    hypothesis: str,
    item: str,
    contrast: str,
    predicted_direction: str = "increase",
) -> dict[str, Any]:
    """Full engagement comparison given the baseline (`pre`) and post responses.

    The ceiling rule keys off the **baseline** (`pre`) top-box. `ceiling` →
    descriptive-only (distributions + top-box CI, no test); `ok` → adds Welch t +
    Mann–Whitney U.
    """
    baseline_top_box = decision_rule.top_box_proportion(pre)
    flag = decision_rule.ceiling_flag(pre)  # single source of truth for the ceiling rule

    result: dict[str, Any] = {
        "id": hid,
        "hypothesis": hypothesis,
        "item": item,
        "scale": "likert",
        "contrast": contrast,
        "predicted_direction": predicted_direction,
        "flag": flag,
        "baseline_top_box": baseline_top_box,
        "distributions": {"pre": _likert_counts(pre), "post": _likert_counts(post)},
        # Top-box / top-2-box difference + CI is always reported (descriptive, §5.1).
        "top_box_diff": sp.topbox_diff(pre, post),
        # Inferential tests only on the `ok` branch.
        "welch": None,
        "mann_whitney": None,
    }
    if flag == decision_rule.OK:
        welch = sp.welch_test(pre, post)
        mw = sp.mann_whitney(pre, post)
        result["welch"] = welch
        result["mann_whitney"] = mw
        # MW soft-downgrade (§5.1): a Welch-significant result the rank-based M–W does
        # not corroborate is scaling-sensitive → suggestive, not confirmatory.
        # Deterministic from the two p-values (both still reported) → no new DOF.
        alpha = decision_rule.ALPHA
        if welch["p"] >= alpha:
            result["robustness"] = "not_significant"
        elif mw["p"] >= alpha:
            result["robustness"] = "scaling_sensitive"
        else:
            result["robustness"] = "confirmatory"
        # Direction annotation: a significant *wrong-direction* effect must not read
        # like a supportive one. Compare the observed sign to the registered prediction.
        diff = welch["mean_diff"]  # post - pre
        observed = "increase" if diff > 0 else "decrease" if diff < 0 else "none"
        result["observed_direction"] = observed
        result["direction_supported"] = (observed == predicted_direction)
    else:
        result["ceiling_note"] = (
            f"Baseline top-box {baseline_top_box:.2f} ≥ {decision_rule.CEILING_THRESHOLD:.2f}: "
            "item saturated at baseline; descriptive distributions only, no inferential test (§5.3)."
        )
    return result


def compare_engagement_tmb(inapp: dict[str, Any], spec: dict[str, str]) -> dict[str, Any]:
    """TMB contrast (arm A baseline vs arm B post) for an engagement item."""
    pre = completer_values(inapp, "A", spec["item"])
    post = completer_values(inapp, "B", spec["item"])
    return compare_engagement(
        pre, post,
        hid=spec["id"], hypothesis=spec["hypothesis"], item=spec["item"],
        contrast="tmb", predicted_direction=spec["predicted_direction"],
    )


# ---------------------------------------------------------------------------
# Driver — the three TMB hypotheses
# ---------------------------------------------------------------------------

def run_tmb(inapp: dict[str, Any]) -> dict[str, dict[str, Any]]:
    """Run H1–H3 against a validated `inapp-eval-1` object. Returns {id: result}."""
    canonical.validate_inapp(inapp)
    results: dict[str, dict[str, Any]] = {"h1-agreement": compare_h1(inapp)}
    for spec in TMB_HYPOTHESES:
        if spec["hypothesis"] == "H1":
            continue
        results[spec["id"]] = compare_engagement_tmb(inapp, spec)
    return results


# ---------------------------------------------------------------------------
# Conditional secondary-confirmatory demographic tier (§5.1a + baseline hypotheses)
# ---------------------------------------------------------------------------

def run_demographic_confirmatory(
    inapp: dict[str, Any], tmb_results: dict[str, dict[str, Any]]
) -> dict[str, Any] | None:
    """Secondary-confirmatory demographic analyses, run **iff** the registrar
    demographics were released (else None; the primary is unaffected). All are
    **main effects** — no `arm × group` interaction anywhere:

    - **§5.1a covariate-adjusted ATE** for H1–H3: the additive ANCOVA
      `outcome ~ arm + sex + race5 + intl + first_gen` (OLS, HC1 SEs), reported with
      the unadjusted estimate on the same subsample. Suppressed on a ceiling-flagged
      engagement item, exactly as the primary test is (§5.3), so the two stay coherent.
    - **Baseline hypotheses**: women / URM / international / first-gen start with
      lower baseline in-class comfort (arm A completers), each a directional
      group-difference contrast.
    """
    if not canonical.has_demographics(inapp):
        return None
    parts = inapp["participants"]

    ancova: dict[str, Any] = {}
    for spec in TMB_HYPOTHESES:
        hid = spec["id"]
        if tmb_results[hid]["flag"] == decision_rule.CEILING:
            ancova[hid] = {"conducted": False, "reason": "ceiling", "item": spec["item"]}
            continue
        res = demographics.additive_ancova(parts, spec["item"], predicted=spec["predicted_direction"])
        ancova[hid] = (
            {"conducted": True, "hypothesis": spec["hypothesis"], **res} if res
            else {"conducted": False, "reason": "insufficient complete-case data",
                  "item": spec["item"]}
        )

    baseline = {
        g["id"]: demographics.group_difference(parts, g, BASELINE_ITEM, arm="A", predicted="lower")
        for g in demographics.GROUPS
    }
    return {"ancova": ancova, "baseline_item": BASELINE_ITEM, "baseline": baseline}
