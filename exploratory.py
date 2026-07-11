"""Exploratory analyses (pre-registration §5.7) — NON-confirmatory, main-effect only.

The retired name-inferred gender proxy is replaced by conditional, registrar-
demographic **group-difference** looks (all single-axis main effects):

- differential **satisfaction ("recommend") by group** — women / URM / international
  / first-gen vs. their complements, across both arms (satisfaction is the universal
  post-completion item), and
- **baseline differences on the other two constructs** (expected peer agreement,
  out-of-class seeking), among arm-A completers. In-class comfort's baseline is the
  *confirmatory* claim (§5, in `comparisons`); these two are its exploratory
  companions — powered group-level looks with no strong prior.

`arm × group` **moderation is deliberately omitted** as underpowered (interaction
MDE ≈ 0.13–0.19 SD vs. a plausible ~0.05 SD differential and a 0.06 SD main-effect
MDE; see §5.7 / plan Non-Goals). There is intentionally **no interaction / moderation
code** here — every look is a main-effect group contrast via `demographics`.

Everything is labeled exploratory and carries **no confirmatory claim**. The whole
tier is conditional on the registrar demographic release; absent, it reports
`available: False` ("not conducted").
"""

from __future__ import annotations

from typing import Any

import canonical
import demographics

# The two exploratory baseline constructs (arm A). In-class comfort is excluded —
# it is the confirmatory baseline hypothesis (§5), run in `comparisons`.
EXPLORATORY_BASELINE_ITEMS = (canonical.PEER_ITEM, "out_of_class_seeking")


def run(inapp: dict[str, Any]) -> dict[str, Any]:
    """Exploratory demographic group-difference looks. Returns `{available: False}`
    when the registrar demographics were not released, so the report renders a
    "not conducted" note rather than empty tables."""
    canonical.validate_inapp(inapp)
    if not canonical.has_demographics(inapp):
        return {"available": False}

    parts = inapp["participants"]
    return {
        "available": True,
        "coverage": demographics.coverage(parts),
        # Satisfaction ("recommend") by group — both arms (universal post item).
        "satisfaction_by_group": {
            g["id"]: demographics.group_difference(parts, g, "satisfaction", predicted="none")
            for g in demographics.GROUPS
        },
        # Baseline (arm A) differences on the two non-confirmatory constructs.
        "baseline_other": {
            item: {
                g["id"]: demographics.group_difference(parts, g, item, arm="A", predicted="none")
                for g in demographics.GROUPS
            }
            for item in EXPLORATORY_BASELINE_ITEMS
        },
    }
