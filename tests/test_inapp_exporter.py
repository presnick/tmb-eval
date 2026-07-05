"""Tests for the in-app exporter: B1->B mapping, B2 drop, coercion, hashing, and
the anonymized user_ref ordering."""

import pytest

import canonical
import inapp_exporter
from canonical import ValidationError

SALT = "test-salt"


def _raw(ref, group, *, started=True, completed=True, peer="50", inc="4", ooc="3"):
    return {
        "user_ref_raw": ref,
        "assignment_group": group,
        "started": started,
        "completed": completed,
        "peer_agreement_raw": peer,
        "in_class_comfort_raw": inc,
        "out_of_class_seeking_raw": ooc,
    }


def _export(rows):
    return inapp_exporter.export_inapp(
        rows, salt=SALT, cohort="2026", generated_at="2026-09-15T12:00:00Z"
    )


def test_export_is_valid_and_maps_b1_to_b():
    obj = _export([_raw("u1", "A"), _raw("u2", "B1")])
    canonical.validate_inapp(obj)
    assert {p["arm"] for p in obj["participants"]} == {"A", "B"}


def test_b2_is_dropped():
    obj = _export([_raw("u1", "A"), _raw("u2", "B2"), _raw("u3", "B1")])
    assert len(obj["participants"]) == 2
    assert all(p["arm"] in ("A", "B") for p in obj["participants"])


def test_unexpected_arm_is_an_error():
    with pytest.raises(ValidationError, match="assignment_group"):
        _export([_raw("u1", "C")])


def test_stringified_values_coerced_and_null_preserved():
    obj = _export([_raw("u1", "A", peer="73", inc="5", ooc=None)])
    r = obj["participants"][0]["responses"]
    assert r == {"peer_agreement": 73, "in_class_comfort": 5, "out_of_class_seeking": None}


def test_empty_string_response_is_null():
    obj = _export([_raw("u1", "A", peer="  ")])
    assert obj["participants"][0]["responses"]["peer_agreement"] is None


@pytest.mark.parametrize("bad", ["abc", "3.5"])
def test_bad_numeric_response_rejected(bad):
    with pytest.raises(ValidationError):
        _export([_raw("u1", "A", inc=bad)])


def test_out_of_range_coerced_value_fails_validation():
    # Coercion succeeds (7 is an int) but canonical validation rejects it.
    with pytest.raises(ValidationError, match="in_class_comfort"):
        _export([_raw("u1", "A", inc="7")])


def test_user_ref_is_salted_hash_and_deterministic():
    obj = _export([_raw("u1", "A")])
    expected = inapp_exporter.hash_user_ref("u1", SALT)
    assert obj["participants"][0]["user_ref"] == expected
    # Different salt -> different ref.
    assert inapp_exporter.hash_user_ref("u1", "other") != expected


def test_numeric_id_never_emitted():
    obj = _export([_raw("u1", "A")])
    p = obj["participants"][0]
    assert "user_ref_raw" not in p and "id" not in p
    assert p["user_ref"] != "u1"  # plaintext id is not leaked


def test_output_ordered_by_user_ref_not_input_order():
    # Feed rows in a deliberately id-sorted input order; output must be sorted by
    # the hashed user_ref, which is uncorrelated with input order.
    rows = [_raw(f"sim-{i:03d}", "A" if i % 2 == 0 else "B1") for i in range(40)]
    obj = _export(rows)
    refs = [p["user_ref"] for p in obj["participants"]]
    assert refs == sorted(refs)
    # And that hash order differs from the input (id) order (overwhelmingly likely).
    input_refs = [inapp_exporter.hash_user_ref(r["user_ref_raw"], SALT) for r in rows]
    assert refs != input_refs


@pytest.mark.parametrize("name, expected", [
    ("Emily", "F"), ("Michael", "M"), ("Priya", "F"), ("Mateo", "M"),
    ("Xin", "unknown"), ("Kwame", "unknown"), (None, "unknown"), ("", "unknown"),
])
def test_classify_gender(name, expected):
    assert inapp_exporter.classify_gender(name) == expected


def test_gender_proxy_emitted_and_name_dropped():
    rows = [_raw("u1", "A"), _raw("u2", "B1")]
    rows[0]["first_name_raw"] = "Emily"
    rows[1]["first_name_raw"] = "Michael"
    obj = _export(rows)
    by_arm = {p["arm"]: p for p in obj["participants"]}
    assert by_arm["A"]["gender_proxy"] == "F"
    assert by_arm["B"]["gender_proxy"] == "M"
    # The name itself is never emitted.
    for p in obj["participants"]:
        assert "first_name_raw" not in p and "first_name" not in p


def test_arm_parity_not_recoverable_from_order():
    # id % 2 -> arm in the input; after sorting by hash, adjacent arms must not
    # follow the input parity pattern (i.e., not strictly alternating A,B,A,B...).
    rows = [_raw(f"sim-{i:03d}", "A" if i % 2 == 0 else "B1") for i in range(60)]
    arms = [p["arm"] for p in _export(rows)["participants"]]
    alternating = all(arms[i] != arms[i + 1] for i in range(len(arms) - 1))
    assert not alternating
