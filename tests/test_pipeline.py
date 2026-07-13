"""Tests for pipeline-level checks — the in-app forced-response integrity check (FB-4)."""

import pipeline


def _full(peer=50, ic=4, oc=3):
    return {"peer_agreement": peer, "in_class_comfort": ic, "out_of_class_seeking": oc}


def _p(user_ref, arm, completed, responses):
    return {"user_ref": user_ref, "arm": arm, "started": True, "completed": completed, "responses": responses}


def _inapp(parts):
    return {"participants": parts}


def test_inapp_integrity_ok_when_completers_have_all_items():
    parts = [_p("a", "A", True, _full()), _p("b", "B", True, _full())]
    r = pipeline.inapp_integrity_check(_inapp(parts))
    assert r["ok"] is True
    assert r["shortfalls"] == []


def test_inapp_integrity_flags_missing_completer_item():
    parts = [_p("a", "A", True, _full(ic=None))]
    r = pipeline.inapp_integrity_check(_inapp(parts))
    assert r["ok"] is False
    assert any("in_class_comfort" in m for m in r["shortfalls"])
    assert r["per_arm"]["A"]["in_class_comfort"]["n_missing"] == 1


def test_inapp_integrity_ignores_non_completers():
    # A non-completer with nulls is not a shortfall — they never reached the items.
    parts = [_p("a", "A", False, {"peer_agreement": None, "in_class_comfort": None, "out_of_class_seeking": None})]
    r = pipeline.inapp_integrity_check(_inapp(parts))
    assert r["ok"] is True
