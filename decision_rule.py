"""Pre-registered decision rule (pre-registration §5.3).

Item-type-specific:

- **Engagement items (H2/H3 and their Sway twins H4/H5) — ceiling rule.** Compute
  the *baseline* group's top-box proportion (share at the top Likert point,
  "Strongly agree" = 5). If it is **≥ 0.60** the item is flagged `ceiling`: a
  supermajority already at the top, ≤ 40% can move up, so we report only
  descriptive distributions + the top-box CI and **no inferential test**.
  Otherwise `ok` and the full inferential result is reported.

- **Percentage item (H1, expected peer agreement) — no floor rule.** A 0–100%
  estimate has no principled floor, so there is no suppression: the test is always
  reported.

The rule returns only a branch flag; it performs no test. The 0.60 boundary is
inclusive (`≥`), so exactly 0.60 flags `ceiling`.
"""

from __future__ import annotations

from typing import Iterable

import canonical

CEILING_THRESHOLD = 0.60

# Two-sided significance level for the confirmatory tests (§5.1 / §5.3).
ALPHA = 0.05

CEILING = "ceiling"
OK = "ok"


def top_box_proportion(values: Iterable[int], *, point: int = canonical.TOP_BOX) -> float:
    """Share of responses at the top Likert point. `values` must be the non-null
    responses of the baseline group. Raises on an empty group (no baseline to
    judge a ceiling against)."""
    vals = list(values)
    if not vals:
        raise ValueError("top_box_proportion: empty baseline group")
    return sum(1 for v in vals if v == point) / len(vals)


def top_n_box_proportion(values: Iterable[int], *, points: tuple[int, ...]) -> float:
    vals = list(values)
    if not vals:
        raise ValueError("top_n_box_proportion: empty group")
    wanted = set(points)
    return sum(1 for v in vals if v in wanted) / len(vals)


def ceiling_flag(baseline_values: Iterable[int]) -> str:
    """`ceiling` if the baseline top-box proportion ≥ 0.60, else `ok`.

    For engagement items only. The caller passes the baseline group's non-null
    responses (arm A for TMB contrasts; the Sway-completer baseline for H4/H5).
    """
    return CEILING if top_box_proportion(baseline_values) >= CEILING_THRESHOLD else OK
