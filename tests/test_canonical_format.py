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


def test_gender_proxy_optional_and_validated():
    obj = _valid_inapp()
    canonical.validate_inapp(obj)              # absent is fine (optional)
    obj["participants"][0]["gender_proxy"] = "F"
    obj["participants"][1]["gender_proxy"] = "unknown"
    canonical.validate_inapp(obj)              # valid values pass
    obj["participants"][0]["gender_proxy"] = "female"
    with pytest.raises(ValidationError, match="gender_proxy"):
        canonical.validate_inapp(obj)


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
