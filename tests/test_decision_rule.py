"""Ceiling decision-rule tests, with emphasis on the 0.60 boundary."""

import pytest

import decision_rule as dr


def _values(top_count: int, total: int) -> list[int]:
    """A list with `top_count` fives (top box) and the rest threes."""
    return [5] * top_count + [3] * (total - top_count)


def test_top_box_proportion():
    assert dr.top_box_proportion(_values(30, 100)) == 0.30
    assert dr.top_box_proportion([5, 5, 4, 3]) == 0.5


def test_empty_baseline_raises():
    with pytest.raises(ValueError):
        dr.top_box_proportion([])


@pytest.mark.parametrize(
    "top, total, expected",
    [
        (599, 1000, dr.OK),        # 0.599  -> ok
        (600, 1000, dr.CEILING),   # 0.600  -> ceiling (inclusive boundary)
        (601, 1000, dr.CEILING),   # 0.601  -> ceiling
        (60, 100, dr.CEILING),     # exactly 0.60
        (59, 100, dr.OK),
    ],
)
def test_ceiling_boundary(top, total, expected):
    assert dr.ceiling_flag(_values(top, total)) == expected


def test_top_n_box():
    # points 4 and 5 among [5,5,4,3,2] -> 3/5
    assert dr.top_n_box_proportion([5, 5, 4, 3, 2], points=(4, 5)) == 0.6
