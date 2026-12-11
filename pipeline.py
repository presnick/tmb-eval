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


def inapp_integrity_check(inapp: dict[str, Any]) -> dict[str, Any]:
    """In-app analogue of `sway.pool_integrity_check` (FB-4).

    Each of the three in-app items is a required interface step — a user cannot
    advance without answering — so among completers item-level missingness is
    **structurally impossible**. Any non-null shortfall is therefore a bug (wrong
    extraction key / join drop / persistence failure), not benign nonresponse. We
    count, per arm × item, completers vs non-null responses and flag any shortfall so
    `report.py` can surface it prominently. The analysis stays complete-case
    regardless (§5.6); this only detects the defect.

    BEFORE INVESTIGATING A SHORTFALL, read `docs/DEVIATIONS.md`. A known event on
    2026-08-11 manually credited two participants whose responses a persistence
    defect had destroyed, so a shortfall of exactly **1 on each arm-B item** is
    expected and already explained. More than that is a genuine finding.
    """
    per_arm: dict[str, Any] = {}
    shortfalls: list[str] = []
    for arm in canonical.ARMS:
        completers = [p for p in inapp["participants"] if p["arm"] == arm and p["completed"]]
        n_comp = len(completers)
        items: dict[str, Any] = {}
        for item in canonical.INAPP_ITEMS:
            n_nonnull = sum(1 for p in completers if p["responses"][item] is not None)
            items[item] = {"n_completers": n_comp, "n_nonnull": n_nonnull, "n_missing": n_comp - n_nonnull}
            if n_nonnull < n_comp:
                shortfalls.append(
                    f"arm {arm} {item}: {n_comp - n_nonnull} of {n_comp} completers missing "
                    f"(forced-response — probable extraction/join bug)"
                )
        per_arm[arm] = items
    return {"ok": not shortfalls, "per_arm": per_arm, "shortfalls": shortfalls}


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


SWAY_DEFERRED_REASON = "Sway data not yet received"


def is_sway_deferred(results: dict[str, Any]) -> bool:
    """True when `analyze` ran without a Sway object (H4/H5 deferred)."""
    return results["sway"].get("status") == "deferred"


def _deferred_block() -> dict[str, Any]:
    return {"status": "deferred", "reason": SWAY_DEFERRED_REASON}


def analyze(inapp: dict[str, Any], sway_obj: dict[str, Any] | None = None) -> dict[str, Any]:
    """Run every registered check + hypothesis and return one structured object.

    `sway_obj=None` defers H4/H5: the Sway results and both Sway integrity blocks
    become `{"status": "deferred", "reason": ...}`. Nothing else reads the Sway
    object, so H1-H3, attrition and the demographic tiers are computed identically
    either way (post-freeze change, see docs/DEVIATIONS.md 2026-12-11).
    """
    canonical.validate_inapp(inapp)
    if sway_obj is not None:
        canonical.validate_sway(sway_obj)

    inapp_integrity = inapp_integrity_check(inapp)
    attrition_result = attrition.run_attrition(inapp)
    tmb = comparisons.run_tmb(inapp)
    if sway_obj is None:
        sway_results = _deferred_block()
        sway_integrity = _deferred_block()
        sway_baseline_integrity = _deferred_block()
    else:
        sway_results = sway.run_sway(inapp, sway_obj)
        _attach_mde(sway_results)
        sway_integrity = sway.pool_integrity_check(inapp, sway_obj)
        sway_baseline_integrity = sway.sway_baseline_integrity(inapp, sway_obj)
    # Conditional demographic tiers (§4.4–§5.7): secondary-confirmatory (ANCOVA +
    # baseline hypotheses) and exploratory group-difference looks. Both no-op when
    # the registrar demographics were not released — the primary above is unaffected.
    demographic_confirmatory = comparisons.run_demographic_confirmatory(inapp, tmb)
    exploratory_result = exploratory.run(inapp)

    return {
        "meta": {
            "cohort": inapp.get("cohort"),
            "inapp_generated_at": inapp.get("generated_at"),
            "sway_generated_at": sway_obj.get("generated_at") if sway_obj is not None else None,
            "inapp_source": inapp.get("source"),
        },
        "inapp_integrity": inapp_integrity,
        "attrition": attrition_result,
        "tmb": tmb,
        "sway": sway_results,
        "sway_integrity": sway_integrity,
        "sway_baseline_integrity": sway_baseline_integrity,
        "demographics": demographic_confirmatory,
        "exploratory": exploratory_result,
    }
