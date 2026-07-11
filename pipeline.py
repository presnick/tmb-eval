"""End-to-end orchestrator: canonical inputs -> a single structured results object.

Runs, in the order the pre-registration requires (gating checks first), the two
registered descriptive gating checks and the five confirmatory hypotheses:

  1. completion-by-arm  (attrition) — gates the completers-only exclusion (Lee bounds)
  2. arm-invariance     (per Sway item) — gates the H4/H5 pooling decision (in run_sway)
  3. H1–H3              (TMB contrasts, comparisons.run_tmb)
  4. H4–H5              (Sway marginal, sway.run_sway)

plus the realized-MDE for the small-n Sway contrasts (§3.4 / §5.4). `report.py`
renders this object; nothing here formats prose.

This orchestrator is a thin composition module (not separately enumerated in the
plan's file list) so the "run the full pipeline" end-to-end path has one entry
point — recorded as a minor Plan Delta.
"""

from __future__ import annotations

import math
from typing import Any

import attrition
import canonical
import comparisons
import exploratory
import sway

# MDE reference (pre-registration §3.4 / §5.4): a two-sample t-test at α=0.05
# two-sided, 80% power. If the realized MDE (in Cohen's d) exceeds this, a null
# Sway result is reported as "inconclusive, not null".
MDE_ALPHA_Z = 1.959963984540054   # z_{1-0.05/2}
MDE_POWER_Z = 0.8416212335729143  # z_{0.80}
MDE_INCONCLUSIVE_D = 0.2


def realized_mde(n_baseline: int, n_post: int) -> float:
    """Minimum detectable standardized effect (Cohen's d) for the realized ns of a
    two-sample comparison, α=0.05 two-sided, 80% power."""
    if n_baseline <= 0 or n_post <= 0:
        return float("inf")
    return (MDE_ALPHA_Z + MDE_POWER_Z) * math.sqrt(1.0 / n_baseline + 1.0 / n_post)


def _attach_mde(sway_results: dict[str, dict[str, Any]]) -> None:
    """Add the realized-MDE / inconclusive-not-null verdict to each Sway result."""
    for r in sway_results.values():
        n_b = r["sway"]["baseline_n"]
        n_p = r["sway"]["post_n"]
        mde = realized_mde(n_b, n_p)
        r["sway"]["mde"] = {
            "d": mde,
            "threshold": MDE_INCONCLUSIVE_D,
            # Only meaningful when the test ran (ok branch) and came back null; the
            # report decides when to surface the "inconclusive, not null" language.
            "exceeds_threshold": mde > MDE_INCONCLUSIVE_D,
        }


def analyze(inapp: dict[str, Any], sway_obj: dict[str, Any]) -> dict[str, Any]:
    """Run every registered check + hypothesis and return one structured object."""
    canonical.validate_inapp(inapp)
    canonical.validate_sway(sway_obj)

    attrition_result = attrition.run_attrition(inapp)
    tmb = comparisons.run_tmb(inapp)
    sway_results = sway.run_sway(inapp, sway_obj)
    _attach_mde(sway_results)
    sway_integrity = sway.pool_integrity_check(inapp, sway_obj)
    # Conditional demographic tiers (§4.4–§5.7): secondary-confirmatory (ANCOVA +
    # baseline hypotheses) and exploratory group-difference looks. Both no-op when
    # the registrar demographics were not released — the primary above is unaffected.
    demographic_confirmatory = comparisons.run_demographic_confirmatory(inapp, tmb)
    exploratory_result = exploratory.run(inapp)

    return {
        "meta": {
            "cohort": inapp.get("cohort"),
            "inapp_generated_at": inapp.get("generated_at"),
            "sway_generated_at": sway_obj.get("generated_at"),
            "inapp_source": inapp.get("source"),
        },
        "attrition": attrition_result,
        "tmb": tmb,
        "sway": sway_results,
        "sway_integrity": sway_integrity,
        "demographics": demographic_confirmatory,
        "exploratory": exploratory_result,
    }
