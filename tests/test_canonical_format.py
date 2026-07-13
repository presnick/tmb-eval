"""Validator tests for both canonical formats (`inapp-eval-1`, `sway-return-1`)."""

import copy

import pytest

import canonical
from canonical import ValidationError


def _valid_inapp() -> dict:
    return {
        "schema_version": "inapp-eval-1",
        "cohort": "2026",
        "generated_at": "2026-09-15T12:00:00Z",
        "source": "db-export",
        "participants": [
            {
                "user_ref": "aaa",
                "arm": "A",
                "started": True,
                "completed": True,
                "responses": {"peer_agreement": 73, "in_class_comfort": 4, "out_of_class_seeking": 5},
            },
            {
                "user_ref": "bbb",
                "arm": "B",
                "started": True,
                "completed": False,
                "responses": {"peer_agreement": None, "in_class_comfort": None, "out_of_class_seeking": None},
            },
        ],
    }


def _valid_sway() -> dict:
    def counts(a, b, c, d, e):
        return {"1": a, "2": b, "3": c, "4": d, "5": e}

    return {
        "schema_version": "sway-return-1",
        "cohort": "2026",
        "generated_at": "2026-09-15T12:00:00Z",
        "completion_flags": [
            {"user_ref": "aaa", "completed": True},
            {"user_ref": "bbb", "completed": False},
        ],
        "post_sway_pools": [
            {"arm": "A", "item": "in_class_comfort", "counts": counts(3, 12, 40, 88, 61)},
            {"arm": "A", "item": "out_of_class_seeking", "counts": counts(6, 20, 55, 80, 43)},
            {"arm": "B", "item": "in_class_comfort", "counts": counts(2, 9, 33, 95, 70)},
            {"arm": "B", "item": "out_of_class_seeking", "counts": counts(5, 17, 49, 86, 52)},
        ],
    }


# --- inapp-eval-1 ---------------------------------------------------------

def test_valid_inapp_passes():
    canonical.validate_inapp(_valid_inapp())


def test_inapp_peer_and_likert_boundaries_ok():
    obj = _valid_inapp()
    obj["participants"][0]["responses"] = {"peer_agreement": 0, "in_class_comfort": 1, "out_of_class_seeking": 5}
    obj["participants"][1]["responses"] = {"peer_agreement": 100, "in_class_comfort": 5, "out_of_class_seeking": 1}
    canonical.validate_inapp(obj)


@pytest.mark.parametrize(
    "mutate, needle",
    [
        (lambda o: o.update(schema_version="inapp-eval-2"), "schema_version"),
        (lambda o: o.update(source="csv"), "source"),
        (lambda o: o["participants"][0].update(arm="B1"), "arm"),
        (lambda o: o["participants"][0].update(arm="B2"), "arm"),
        (lambda o: o["participants"][0]["responses"].update(peer_agreement=101), "peer_agreement"),
        (lambda o: o["participants"][0]["responses"].update(peer_agreement=-1), "peer_agreement"),
        (lambda o: o["participants"][0]["responses"].update(in_class_comfort=0), "in_class_comfort"),
        (lambda o: o["participants"][0]["responses"].update(in_class_comfort=6), "in_class_comfort"),
        (lambda o: o["participants"][0]["responses"].update(out_of_class_seeking=3.5), "out_of_class_seeking"),
        (lambda o: o["participants"][0]["responses"].pop("in_class_comfort"), "keys must be exactly"),
        (lambda o: o["participants"][0].update(completed=True, started=False), "requires started"),
        (lambda o: o["participants"][0].update(started="yes"), "started"),
    ],
)
def test_inapp_rejections(mutate, needle):
    obj = _valid_inapp()
    mutate(obj)
    with pytest.raises(ValidationError) as exc:
        canonical.validate_inapp(obj)
    assert needle in str(exc.value)


def test_inapp_duplicate_user_ref_rejected():
    obj = _valid_inapp()
    obj["participants"][1]["user_ref"] = "aaa"
    with pytest.raises(ValidationError, match="duplicate"):
        canonical.validate_inapp(obj)


def test_satisfaction_optional_and_validated():
    obj = _valid_inapp()
    canonical.validate_inapp(obj)              # absent is fine (optional)
    obj["participants"][0]["satisfaction"] = 5
    obj["participants"][1]["satisfaction"] = None   # null (non-completer) is fine
    canonical.validate_inapp(obj)
    obj["participants"][0]["satisfaction"] = 6      # out of 1-5 range
    with pytest.raises(ValidationError, match="satisfaction"):
        canonical.validate_inapp(obj)


def _demo(sex="female", race5="White", urm=False, intl=False, first_gen=True):
    return {"sex": sex, "race5": race5, "urm": urm, "intl": intl, "first_gen": first_gen}


def test_demographics_optional_all_or_none():
    obj = _valid_inapp()
    canonical.validate_inapp(obj)              # absent on all is fine
    # Present on every participant → valid.
    for p in obj["participants"]:
        p["demographics"] = _demo()
    canonical.validate_inapp(obj)
    # Present on some but not all → rejected (registrar join is all-or-none).
    del obj["participants"][1]["demographics"]
    with pytest.raises(ValidationError, match="all-or-none"):
        canonical.validate_inapp(obj)


def test_demographics_null_fields_allowed():
    obj = _valid_inapp()
    for p in obj["participants"]:
        p["demographics"] = {"sex": None, "race5": None, "urm": None, "intl": None, "first_gen": None}
    canonical.validate_inapp(obj)              # a non-match / unreleased field → null


@pytest.mark.parametrize(
    "mutate, needle",
    [
        (lambda d: d.update(sex="F"), "sex"),
        (lambda d: d.update(race5="Latino"), "race5"),
        (lambda d: d.update(urm="yes"), "urm"),
        (lambda d: d.update(intl=1), "intl"),
        (lambda d: d.update(first_gen="true"), "first_gen"),
        (lambda d: d.update(citizenship="US"), "unexpected keys"),
    ],
)
def test_demographics_rejections(mutate, needle):
    obj = _valid_inapp()
    for p in obj["participants"]:
        p["demographics"] = _demo()
    mutate(obj["participants"][0]["demographics"])
    with pytest.raises(ValidationError) as exc:
        canonical.validate_inapp(obj)
    assert needle in str(exc.value)


def test_code_race_and_urm_mapping():
    # Delivered RO `Ethnic Group Descrshort` short labels (roster-2026-July7.csv).
    assert canonical.code_race("White") == ("White", False)
    assert canonical.code_race("Asian") == ("Asian", False)
    assert canonical.code_race("Black") == ("Black", True)
    assert canonical.code_race("Hispanic") == ("Hispanic", True)
    # Native American → URM but folds to Other/Multiple in race5 (the asymmetry).
    assert canonical.code_race("Native Amr") == ("Other/Multiple", True)
    assert canonical.code_race("Hawaiian") == ("Other/Multiple", False)
    assert canonical.code_race("2 or More") == ("Other/Multiple", False)
    assert canonical.code_race("Klingon") == ("Other/Multiple", False)   # rare → Other
    assert canonical.code_race("Not Indic") == (None, None)              # missing sentinel
    assert canonical.code_race(None) == (None, None)
    assert canonical.code_race("  ") == (None, None)


def test_code_sex_intl_first_gen_mapping():
    # Sex: F/M → canonical; "U"/unknown/blank → None.
    assert canonical.code_sex("F") == "female"
    assert canonical.code_sex("M") == "male"
    assert canonical.code_sex("U") is None
    assert canonical.code_sex(None) is None
    # Citizenship → intl: only non-resident is international; PR is domestic.
    assert canonical.code_intl("Non Res.") is True
    assert canonical.code_intl("U.S. Citzn") is False
    assert canonical.code_intl("Perm. Res.") is False
    assert canonical.code_intl(None) is None
    # First-gen: Y/N → bool; blank/other → None (never bool("N") == True).
    assert canonical.code_first_gen("Y") is True
    assert canonical.code_first_gen("N") is False
    assert canonical.code_first_gen("") is None
    assert canonical.code_first_gen(None) is None


def test_small_cell_suppression_at_k():
    assert canonical.small_cell_suppressed(9) is True
    assert canonical.small_cell_suppressed(10) is False    # k=10, inclusive floor
    assert canonical.SMALL_CELL_K == 10


def test_has_demographics_detects_join():
    obj = _valid_inapp()
    assert canonical.has_demographics(obj) is False
    for p in obj["participants"]:
        p["demographics"] = _demo()
    assert canonical.has_demographics(obj) is True


def test_inapp_bool_is_not_a_valid_response():
    # bool is an int subclass; it must not slip through the range check.
    obj = _valid_inapp()
    obj["participants"][0]["responses"]["in_class_comfort"] = True
    with pytest.raises(ValidationError, match="in_class_comfort"):
        canonical.validate_inapp(obj)


# --- sway-return-1 --------------------------------------------------------

def test_valid_sway_passes():
    canonical.validate_sway(_valid_sway())


@pytest.mark.parametrize(
    "mutate, needle",
    [
        (lambda o: o.update(schema_version="sway-return-2"), "schema_version"),
        (lambda o: o["post_sway_pools"][0].update(arm="B1"), "arm"),
        (lambda o: o["post_sway_pools"].pop(), "missing pools"),
        (lambda o: o["post_sway_pools"][0]["counts"].pop("3"), "keys must be exactly"),
        (lambda o: o["post_sway_pools"][0]["counts"].update({"5": -1}), "non-negative"),
        (lambda o: o["post_sway_pools"][0]["counts"].update({"5": 2.5}), "non-negative"),
        (lambda o: o["completion_flags"][0].update(completed="yes"), "completed"),
    ],
)
def test_sway_rejections(mutate, needle):
    obj = _valid_sway()
    mutate(obj)
    with pytest.raises(ValidationError) as exc:
        canonical.validate_sway(obj)
    assert needle in str(exc.value)


def test_sway_duplicate_pool_rejected():
    obj = _valid_sway()
    # Overwrite the last pool's identity so (B, out_of_class_seeking) is missing and
    # (A, in_class_comfort) is duplicated.
    obj["post_sway_pools"][3] = copy.deepcopy(obj["post_sway_pools"][0])
    with pytest.raises(ValidationError):
        canonical.validate_sway(obj)


# --- shared hashing + de-identification (FB-6/FB-7) -----------------------

def test_hash_referral_normalizes_and_matches_across_sides():
    # inapp and Sway sides MUST produce the same hash for the same email regardless
    # of case/whitespace, so the two artifacts join by value.
    a = canonical.hash_referral("  Foo@UMich.edu ", "salt")
    b = canonical.hash_referral("foo@umich.edu", "salt")
    assert a == b
    assert canonical.is_hashed_ref(a)


def test_hash_referral_empty_salt_rejected():
    with pytest.raises(ValidationError, match="salt"):
        canonical.hash_referral("foo@umich.edu", "")


def test_hash_referral_empty_ref_rejected():
    with pytest.raises(ValidationError, match="referral id"):
        canonical.hash_referral("   ", "salt")


def test_is_hashed_ref():
    assert canonical.is_hashed_ref("a" * 64)
    assert not canonical.is_hashed_ref("plaintext@umich.edu")
    assert not canonical.is_hashed_ref("A" * 64)      # uppercase hex not accepted
    assert not canonical.is_hashed_ref("a" * 63)


def test_finalize_sway_deorders_flags_by_hash():
    # FB-6: flags come out sorted by hashed user_ref, independent of input order.
    salt = "salt"
    refs = [canonical.hash_referral(f"user{i}@umich.edu", salt) for i in range(5)]
    scrambled = list(reversed(refs))
    obj = canonical.finalize_sway(
        cohort="2026", generated_at="2026-09-15T12:00:00Z",
        completion_flags=[{"user_ref": r, "completed": True} for r in scrambled],
        post_sway_pools=_valid_sway()["post_sway_pools"],
    )
    out = [f["user_ref"] for f in obj["completion_flags"]]
    assert out == sorted(refs)


def test_finalize_sway_rejects_plaintext_ref():
    # FB-7: a non-hashed (plaintext) ref is a de-identification leak, not waved through.
    with pytest.raises(ValidationError, match="64-hex"):
        canonical.finalize_sway(
            cohort="2026", generated_at="2026-09-15T12:00:00Z",
            completion_flags=[{"user_ref": "plaintext@umich.edu", "completed": True}],
            post_sway_pools=_valid_sway()["post_sway_pools"],
        )
