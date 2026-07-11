"""Tests for the in-app exporter: B1->B mapping, B2 drop, coercion, hashing, and
the anonymized user_ref ordering."""

import pytest

import canonical
import inapp_exporter
from canonical import ValidationError

SALT = "test-salt"


def _raw(ref, group, *, started=True, completed=True, peer="50", inc="4", ooc="3", recommend="5"):
    return {
        "user_ref_raw": ref,
        "assignment_group": group,
        "started": started,
        "completed": completed,
        "peer_agreement_raw": peer,
        "in_class_comfort_raw": inc,
        "out_of_class_seeking_raw": ooc,
        "recommend_raw": recommend,
    }


def _export(rows, **kw):
    return inapp_exporter.export_inapp(
        rows, salt=SALT, cohort="2026", generated_at="2026-09-15T12:00:00Z", **kw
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


def test_satisfaction_coerced_and_null_preserved():
    obj = _export([_raw("u1", "A", recommend="4"), _raw("u2", "B1", recommend=None)])
    by_arm = {p["arm"]: p for p in obj["participants"]}
    assert by_arm["A"]["satisfaction"] == 4
    assert by_arm["B"]["satisfaction"] is None


def test_no_registrar_means_no_demographics():
    # Default (no registrar arg) → the demographic tiers no-op.
    obj = _export([_raw("u1", "A"), _raw("u2", "B1")])
    for p in obj["participants"]:
        assert "demographics" not in p
    assert canonical.has_demographics(obj) is False


def test_registrar_join_codes_demographics_and_drops_raw_id():
    # Registrar records carry the RAW RO column names + values (as delivered); the
    # coding to canonical fields happens in the exporter via canonical.code_*.
    registrar = {
        "u1": {"Sex": "F", "Ethnic Group Descrshort": "Black",
               "Citizenship Status Descrshort": "U.S. Citzn",
               "First Gen Undergraduate Stdnt Ind": "Y"},
        # u2 has no registrar match → an all-null demographics dict.
    }
    obj = _export([_raw("u1", "A"), _raw("u2", "B1")], registrar=registrar)
    assert canonical.has_demographics(obj)
    by_ref = {p["user_ref"]: p for p in obj["participants"]}
    matched = by_ref[inapp_exporter.hash_user_ref("u1", SALT)]["demographics"]
    assert matched == {"sex": "female", "race5": "Black", "urm": True, "intl": False, "first_gen": True}
    unmatched = by_ref[inapp_exporter.hash_user_ref("u2", SALT)]["demographics"]
    assert unmatched == {"sex": None, "race5": None, "urm": None, "intl": None, "first_gen": None}
    # The raw referral id (the join key) is never emitted.
    for p in obj["participants"]:
        assert "user_ref_raw" not in p


def test_registrar_first_gen_N_is_false_not_truthy():
    # Regression: the raw indicator is a string, so a naive bool("N") would be
    # True. "N" must decode to False, "Non Res." to intl True.
    registrar = {"u1": {"Sex": "M", "Ethnic Group Descrshort": "White",
                        "Citizenship Status Descrshort": "Non Res.",
                        "First Gen Undergraduate Stdnt Ind": "N"}}
    obj = _export([_raw("u1", "A")], registrar=registrar)
    demo = obj["participants"][0]["demographics"]
    assert demo["first_gen"] is False
    assert demo["intl"] is True
    assert demo["sex"] == "male" and demo["race5"] == "White" and demo["urm"] is False


def test_registrar_join_is_all_or_none_and_validates():
    # Every participant gets a demographics dict, so the all-or-none validator passes.
    registrar = {"u1": {"Sex": "M", "Ethnic Group Descrshort": "White",
                        "Citizenship Status Descrshort": "U.S. Citzn",
                        "First Gen Undergraduate Stdnt Ind": "N"}}
    obj = _export([_raw("u1", "A"), _raw("u2", "B1")], registrar=registrar)
    canonical.validate_inapp(obj)
    assert all("demographics" in p for p in obj["participants"])


def test_registrar_unknown_sex_degrades_to_null():
    registrar = {"u1": {"Sex": "U", "Ethnic Group Descrshort": "Asian",
                        "Citizenship Status Descrshort": "Non Res.",
                        "First Gen Undergraduate Stdnt Ind": "Y"}}
    obj = _export([_raw("u1", "A")], registrar=registrar)
    demo = obj["participants"][0]["demographics"]
    assert demo["sex"] is None          # "U" not F/M → null
    assert demo["race5"] == "Asian" and demo["intl"] is True


def test_arm_parity_not_recoverable_from_order():
    # id % 2 -> arm in the input; after sorting by hash, adjacent arms must not
    # follow the input parity pattern (i.e., not strictly alternating A,B,A,B...).
    rows = [_raw(f"sim-{i:03d}", "A" if i % 2 == 0 else "B1") for i in range(60)]
    arms = [p["arm"] for p in _export(rows)["participants"]]
    alternating = all(arms[i] != arms[i + 1] for i in range(len(arms) - 1))
    assert not alternating
