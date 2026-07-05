"""Tests for the Sway adapter: B1->B mapping, B2 drop, scale flip, hashing, and
validation."""

import hashlib

import pytest

import canonical
import sway_adapter
from canonical import ValidationError


def _counts(a, b, c, d, e):
    return {"1": a, "2": b, "3": c, "4": d, "5": e}


def _raw(arm_label_b="B1", *, extra_pools=None, flags=None, reverse=False):
    """A raw Sway export tagged with arm labels A / <arm_label_b>."""
    # If reverse=True, the counts are authored on a reversed scale so the adapter
    # should flip them back to canonical.
    ic = _counts(3, 12, 40, 88, 61)
    oc = _counts(6, 20, 55, 80, 43)
    ic_b = _counts(2, 9, 33, 95, 70)
    oc_b = _counts(5, 17, 49, 86, 52)
    pools = [
        {"arm": "A", "item": "in_class_comfort", "counts": ic},
        {"arm": "A", "item": "out_of_class_seeking", "counts": oc},
        {"arm": arm_label_b, "item": "in_class_comfort", "counts": ic_b},
        {"arm": arm_label_b, "item": "out_of_class_seeking", "counts": oc_b},
    ]
    if extra_pools:
        pools.extend(extra_pools)
    return {
        "schema_version": "sway-return-1",
        "cohort": "2026",
        "generated_at": "2026-09-15T12:00:00Z",
        "completion_flags": flags if flags is not None else [{"user_ref": "u1", "completed": True}],
        "post_sway_pools": pools,
    }


def test_b1_mapped_to_b():
    obj = sway_adapter.adapt(_raw("B1"))
    canonical.validate_sway(obj)
    assert {p["arm"] for p in obj["post_sway_pools"]} == {"A", "B"}


def test_already_canonical_passthrough():
    obj = sway_adapter.adapt(_raw("B"))
    canonical.validate_sway(obj)
    assert {p["arm"] for p in obj["post_sway_pools"]} == {"A", "B"}


def test_b2_pool_dropped():
    extra = [
        {"arm": "B2", "item": "in_class_comfort", "counts": _counts(1, 1, 1, 1, 1)},
        {"arm": "B2", "item": "out_of_class_seeking", "counts": _counts(1, 1, 1, 1, 1)},
    ]
    obj = sway_adapter.adapt(_raw("B1", extra_pools=extra))
    assert len(obj["post_sway_pools"]) == 4
    assert all(p["arm"] in ("A", "B") for p in obj["post_sway_pools"])


def test_reverse_scale_flips_counts():
    obj = sway_adapter.adapt(_raw("B1"), reverse_scale=True)
    # Arm A in_class was authored 1..5 = 3,12,40,88,61; reversed -> 61,88,40,12,3.
    a_ic = next(p for p in obj["post_sway_pools"] if p["arm"] == "A" and p["item"] == "in_class_comfort")
    assert a_ic["counts"] == {"1": 61, "2": 88, "3": 40, "4": 12, "5": 3}


def test_salt_hashes_completion_flag_refs():
    obj = sway_adapter.adapt(_raw("B1"), salt="s3cr3t")
    expected = hashlib.sha256(b"s3cr3t:u1").hexdigest()
    assert obj["completion_flags"][0]["user_ref"] == expected


def test_no_salt_passes_refs_through():
    obj = sway_adapter.adapt(_raw("B1"))
    assert obj["completion_flags"][0]["user_ref"] == "u1"


def test_unexpected_arm_rejected():
    obj = _raw("B1")
    obj["post_sway_pools"][0]["arm"] = "Z"
    with pytest.raises(ValidationError, match="arm"):
        sway_adapter.adapt(obj)


def test_malformed_missing_pool_rejected():
    obj = _raw("B1")
    obj["post_sway_pools"].pop()  # now missing (B, out_of_class_seeking)
    with pytest.raises(ValidationError, match="missing pools"):
        sway_adapter.adapt(obj)


def test_collision_after_mapping_rejected():
    # A raw export that has both a B and a B1 pool for the same item collides.
    extra = [{"arm": "B", "item": "in_class_comfort", "counts": _counts(1, 1, 1, 1, 1)}]
    with pytest.raises(ValidationError, match="duplicate"):
        sway_adapter.adapt(_raw("B1", extra_pools=extra))
