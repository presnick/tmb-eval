"""Shared demographic machinery for the conditional tiers (§4.4–§5.7).

The registrar-demographic layer (§4.4) is **conditional** on an IRB + data-steward
release. Everything here no-ops cleanly when the `inapp-eval-1` object carries no
`demographics` (`canonical.has_demographics` is False), so the primary H1–H5
pipeline is unaffected and the pre-registration freezes independent of the release.

Every demographic analysis is a **main effect** — single-axis group contrasts and
an **additive** ANCOVA. There is deliberately **no interaction / moderation code**
here: the `arm × group` moderation was dropped as underpowered (pre-registration
§5.7 / plan Non-Goals). This module is the single source of the shared pieces so the
confirmatory (`comparisons`) and exploratory (`exploratory`) tiers agree:

- `GROUPS` — the four registered single-axis contrasts (sex, URM, international,
  first-generation), each a fixed focal-vs-reference split (no data-dependent
  collapsing).
- `group_difference` — a two-sample Welch mean contrast (focal − reference) on an
  item, among completers (optionally within one arm), with k-anon small-cell
  suppression (`canonical.SMALL_CELL_K`) and coverage.
- `additive_ancova` — the §5.1a covariate-adjusted arm effect (OLS, HC1 SEs),
  reported with the unadjusted estimate on the same complete-case subsample.
- `coverage` — per-field demographic coverage among completers.
"""

from __future__ import annotations

from typing import Any

import canonical
import stats_primitives as sp

# The four registered single-axis group contrasts (§4.4). `focal` is the group the
# baseline hypotheses predict starts lower; `reference` is its complement. Coding is
# fixed a priori. URM here is the Black+Hispanic+Native-American flag (a distinct
# stored field), NOT derived from the 5-bucket `race5`.
GROUPS = (
    {"id": "sex", "field": "sex", "focal": "female", "reference": "male",
     "label": "women vs men", "focal_label": "women", "reference_label": "men"},
    {"id": "urm", "field": "urm", "focal": True, "reference": False,
     "label": "URM vs non-URM", "focal_label": "URM", "reference_label": "non-URM"},
    {"id": "intl", "field": "intl", "focal": True, "reference": False,
     "label": "international vs domestic", "focal_label": "international",
     "reference_label": "domestic"},
    {"id": "firstgen", "field": "first_gen", "focal": True, "reference": False,
     "label": "first-gen vs continuing", "focal_label": "first-generation",
     "reference_label": "continuing-generation"},
)

# Covariates for the additive ANCOVA (§5.1a): `outcome ~ arm + sex + race5 + intl +
# first_gen`. Race enters as the 5-bucket `race5`; URM is NOT a covariate (it is only
# the confirmatory baseline contrast).
ANCOVA_COVARIATES = ("sex", "race5", "intl", "first_gen")


def _value(p: dict[str, Any], item: str) -> Any:
    """A participant's value for `item`: the top-level satisfaction field, or one of
    the three canonical response items."""
    if item == "satisfaction":
        return p.get("satisfaction")
    return p["responses"].get(item)


def _demo(p: dict[str, Any]) -> dict[str, Any]:
    return p.get("demographics") or {}


def split_values(
    participants: list[dict[str, Any]], group: dict[str, Any], item: str, *, arm: str | None = None
) -> tuple[list[float], list[float]]:
    """(focal_values, reference_values): non-null `item` values among completers
    (optionally restricted to `arm`) split by the group's focal/reference value.
    Participants missing the grouping field are dropped (complete-case)."""
    focal: list[float] = []
    reference: list[float] = []
    for p in participants:
        if not p["completed"]:
            continue
        if arm is not None and p["arm"] != arm:
            continue
        g = _demo(p).get(group["field"])
        if g is None:
            continue
        v = _value(p, item)
        if v is None:
            continue
        if g == group["focal"]:
            focal.append(v)
        elif g == group["reference"]:
            reference.append(v)
    return focal, reference


def group_difference(
    participants: list[dict[str, Any]],
    group: dict[str, Any],
    item: str,
    *,
    arm: str | None = None,
    predicted: str = "lower",
    k: int = canonical.SMALL_CELL_K,
) -> dict[str, Any]:
    """Two-sample Welch mean contrast (focal − reference) on `item`.

    Returns ns, per-group means, and — if both cells clear the k-anon disclosure
    floor and have ≥2 responses — the Welch difference, 95% CI, and p. Otherwise
    `suppressed=True` with descriptive means only (no test). `predicted` records the
    registered direction for the report layer.
    """
    focal, reference = split_values(participants, group, item, arm=arm)
    n_focal, n_ref = len(focal), len(reference)
    result: dict[str, Any] = {
        "id": group["id"],
        "label": group["label"],
        "focal_label": group["focal_label"],
        "reference_label": group["reference_label"],
        "item": item,
        "predicted_direction": predicted,
        "n_focal": n_focal,
        "n_reference": n_ref,
        "mean_focal": (sum(focal) / n_focal) if n_focal else None,
        "mean_reference": (sum(reference) / n_ref) if n_ref else None,
        "suppressed": False,
        "welch": None,
        "diff": None,
    }
    if canonical.small_cell_suppressed(n_focal, k=k) or canonical.small_cell_suppressed(n_ref, k=k):
        result["suppressed"] = True
        result["suppressed_reason"] = f"a group cell is below the k={k} disclosure floor"
        return result
    if n_focal < 2 or n_ref < 2:
        result["suppressed"] = True
        result["suppressed_reason"] = "a group has too few responses for a variance"
        return result
    w = sp.welch_test(reference, focal)  # oriented focal − reference (post = focal)
    result["welch"] = w
    result["diff"] = w["mean_diff"]
    # Direction annotation for the priored (confirmatory) baseline contrasts: a
    # significant *wrong-direction* gap must not read like a supportive one (mirrors
    # comparisons.compare_engagement). Exploratory looks pass predicted="none" and get
    # no flag — they carry no registered direction to contradict.
    if predicted != "none":
        observed = "lower" if w["mean_diff"] < 0 else "higher" if w["mean_diff"] > 0 else "none"
        result["observed_direction"] = observed
        result["direction_supported"] = observed == predicted
    return result


def additive_ancova(
    participants: list[dict[str, Any]], item: str, *,
    covariates: tuple[str, ...] = ANCOVA_COVARIATES, predicted: str | None = None,
) -> dict[str, Any] | None:
    """Additive OLS ANCOVA (§5.1a): `item ~ arm + sex + race5 + intl + first_gen`
    with HC-robust (HC1) SEs, complete-case over the covariates and both arms.

    Additive **by design** (`+`, never `*`): main effects only, no crossing, so no
    moderation and no small-cell fragility (additive covariates borrow strength; no
    crossed cell is separately estimated). Returns the adjusted arm (B − A) effect
    and the **unadjusted** Welch on the same subsample, or None if demographics are
    absent / the complete-case subsample lacks two usable arms.
    """
    import pandas as pd
    import statsmodels.formula.api as smf

    rows: list[dict[str, Any]] = []
    for p in participants:
        if not p["completed"]:
            continue
        demo = p.get("demographics")
        if not demo:
            continue
        y = _value(p, item)
        if y is None or any(demo.get(c) is None for c in covariates):
            continue
        rows.append({
            "y": float(y),
            "arm": p["arm"],
            "sex": demo["sex"],
            "race5": demo["race5"],
            "intl": bool(demo["intl"]),
            "first_gen": bool(demo["first_gen"]),
        })
    if not rows:
        return None
    df = pd.DataFrame(rows)
    a = df.loc[df["arm"] == "A", "y"].tolist()
    b = df.loc[df["arm"] == "B", "y"].tolist()
    if len(a) < 2 or len(b) < 2:
        return None

    model = smf.ols(
        "y ~ C(arm) + C(sex) + C(race5) + intl + first_gen", data=df
    ).fit(cov_type="HC1")
    term = "C(arm)[T.B]"  # arm B relative to A (alphabetical reference)
    ci = model.conf_int().loc[term]
    coef = float(model.params[term])
    result: dict[str, Any] = {
        "item": item,
        "n": int(len(df)),
        "n_A": int(len(a)),
        "n_B": int(len(b)),
        "adjusted": {
            "coef": coef,
            "se": float(model.bse[term]),
            "ci_low": float(ci.iloc[0]),
            "ci_high": float(ci.iloc[1]),
            "p": float(model.pvalues[term]),
        },
        # Unadjusted (Welch) on the SAME complete-case subsample; b − a = B − A.
        "unadjusted_subsample": sp.welch_test(a, b),
    }
    # Direction annotation on the adjusted arm effect (B − A), so a significant
    # wrong-direction adjusted estimate cannot read like a supportive one — the same
    # guard the primary carries (§5.1a makes the "same directional claim as the primary").
    if predicted is not None:
        observed = "increase" if coef > 0 else "decrease" if coef < 0 else "none"
        result["predicted_direction"] = predicted
        result["observed_direction"] = observed
        result["direction_supported"] = observed == predicted
    return result


def coverage(
    participants: list[dict[str, Any]], *, fields: tuple[str, ...] = canonical.DEMOGRAPHIC_FIELDS
) -> dict[str, Any]:
    """Per-field demographic coverage among completers (complete-case denominators)
    plus a k-anon-suppressed race5 category breakdown."""
    completers = [p for p in participants if p["completed"]]
    n = len(completers)
    out: dict[str, Any] = {"n_completers": n, "fields": {}}
    for f in fields:
        present = sum(1 for p in completers if _demo(p).get(f) is not None)
        out["fields"][f] = {
            "n_present": present,
            "coverage_rate": (present / n) if n else float("nan"),
        }
    race_counts: dict[str, int] = {}
    for p in completers:
        r = _demo(p).get("race5")
        if r is not None:
            race_counts[r] = race_counts.get(r, 0) + 1
    # Published category counts are suppressed below the k-anon floor (None = suppressed).
    out["race5_counts"] = {
        r: (None if canonical.small_cell_suppressed(c) else c)
        for r, c in sorted(race_counts.items())
    }
    return out
