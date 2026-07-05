"""Exploratory analyses (pre-registration §5.7) — NON-confirmatory.

Currently one line: a **gender subgroup look** at whether the TMB module effect
(H1–H3) is *moderated* by a coarse, name-inferred gender proxy. For each item we
compute the arm A→B effect **within** each proxy stratum and the **interaction**
(difference-in-differences, F minus M) via a lightweight two-independent-groups
combination — no regression machinery (consistent with the confirmatory non-goals).

Everything here carries **no confirmatory claim** and is labeled exploratory in
output. The proxy is noisy and differentially less accurate for unisex / non-Western
names, so it partly stands in for name/culture rather than gender; misclassification
*attenuates* the interaction, so a null here is not dispositive.

The "satisfaction by gender" line in §5.7 is out of scope for this code — satisfaction
lives in the post-completion survey, a different dataset not carried by `inapp-eval-1`.
"""

from __future__ import annotations

import math
from typing import Any

from scipy import stats

import canonical
import comparisons
import stats_primitives as sp

STRATA = ("F", "M")
_Z_95 = 1.959963984540054


def _gender(p: dict[str, Any]) -> str:
    return p.get("gender_proxy") or "unknown"


def _completer_values(inapp: dict[str, Any], arm: str, item: str, gender: str) -> list[int]:
    return [
        p["responses"][item]
        for p in inapp["participants"]
        if p["arm"] == arm and p["completed"] and _gender(p) == gender
        and p["responses"][item] is not None
    ]


def _stratum_effect(pre: list[int], post: list[int]) -> dict[str, Any] | None:
    """Arm A→B effect within one stratum: Welch mean difference + its exact SE.
    Returns None if either side is too small for a variance."""
    if len(pre) < 2 or len(post) < 2:
        return None
    w = sp.welch_test(pre, post)
    se = math.sqrt(w["sd_pre"] ** 2 / w["n_pre"] + w["sd_post"] ** 2 / w["n_post"])
    return {
        "n_pre": w["n_pre"], "n_post": w["n_post"],
        "effect": w["mean_diff"], "se": se,
        "ci_low": w["ci_low"], "ci_high": w["ci_high"], "p": w["p"],
    }


def _moderation(inapp: dict[str, Any], spec: dict[str, str]) -> dict[str, Any]:
    item = spec["item"]
    strata = {
        g: _stratum_effect(
            _completer_values(inapp, "A", item, g),
            _completer_values(inapp, "B", item, g),
        )
        for g in STRATA
    }

    interaction = None
    if strata["F"] and strata["M"]:
        f, m = strata["F"], strata["M"]
        did = f["effect"] - m["effect"]                       # F minus M
        se = math.sqrt(f["se"] ** 2 + m["se"] ** 2)
        if se > 0:
            z = did / se
            p = float(2 * stats.norm.sf(abs(z)))
        else:
            # Degenerate (zero within-stratum variance) — p is undefined.
            z, p = float("nan"), float("nan")
        interaction = {
            "diff_in_diff": did, "se": se, "z": z, "p": p,
            "ci_low": did - _Z_95 * se, "ci_high": did + _Z_95 * se,
        }

    return {
        "id": spec["id"], "hypothesis": spec["hypothesis"], "item": item,
        "scale": spec["scale"], "predicted_direction": spec["predicted_direction"],
        "strata": strata, "interaction": interaction,
    }


def _coverage(inapp: dict[str, Any]) -> dict[str, Any]:
    completers = [p for p in inapp["participants"] if p["completed"]]
    counts = {g: 0 for g in canonical.GENDER_VALUES}
    for p in completers:
        counts[_gender(p)] += 1
    n = len(completers)
    classified = counts["F"] + counts["M"]
    return {
        "n_completers": n,
        "counts": counts,
        "classified_rate": (classified / n) if n else float("nan"),
        "unknown_rate": (counts["unknown"] / n) if n else float("nan"),
    }


def run(inapp: dict[str, Any]) -> dict[str, Any]:
    """Gender-moderation of H1–H3 (exploratory). Returns coverage + per-hypothesis
    stratified effects and the interaction."""
    canonical.validate_inapp(inapp)
    return {
        "coverage": _coverage(inapp),
        "by_hypothesis": {spec["id"]: _moderation(inapp, spec) for spec in comparisons.TMB_HYPOTHESES},
    }
