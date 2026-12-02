"""WATSON 137 stage 1: rdl_offer is a witness that a released preload's attached entry entered
the asked TOPK window. Must fail on the old exact-equal comparator (0 rows -> now 1).
"""
import os
import sys
import types

os.environ.setdefault("TETHER_AGENT_SEED", "0")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tether  # noqa: E402


def stub():
    o = types.SimpleNamespace()
    o._running_step = "ACCEPT"
    o.cycle = 1
    o.rows = []
    o._rdl = {"rank": {"e1": ((0, 1), "p1")}, "preloads": {"p1": object()},
              "offered": set(), "rows": [], "stats_n": {}, "cluster_of": {}}
    o._rdl_row = lambda *a, **k: o.rows.append((a[2], k))
    o._rdl_offers = types.MethodType(tether.Agent._rdl_offers, o)
    return o


def test_offer_fires_without_an_exact_equal_plain_entry():
    o = stub()
    keyed = [(((0,), (0,), ()), (0, 1), ("e1", 1.0))]
    o._rdl_offers(keyed, [keyed[0][2]], "s0")
    assert len(o.rows) == 1 and o.rows[0][0] == "rdl_offer", o.rows
    assert o.rows[0][1]["entry"] == "e1"
    assert "p1" in o._rdl["offered"], "the offer must be once per preload"


def test_offer_fires_at_most_once_per_preload():
    o = stub()
    keyed = [(((0,), (0,), ()), (0, 1), ("e1", 1.0))]
    o._rdl_offers(keyed, [keyed[0][2]], "s0")
    o._rdl_offers(keyed, [keyed[0][2]], "s0")
    assert len(o.rows) == 1, o.rows


def test_released_preloads_contribute_attached_entries_as_low_weight_candidates():
    o = stub()
    o._rdl["released"] = {"p1", "p2"}
    o._rdl["by_entry"] = {"e1": ["p1"], "e2": ["p2"], "e3": ["never-released"]}
    o._rdl_candidates = types.MethodType(tether.Agent._rdl_candidates, o)
    got = o._rdl_candidates([("lit0", 1.0), ("e1", 0.5)])
    assert got == [("e2", 0.0)], got
    assert all(w == 0.0 for _e, w in got), "candidates must enter at the lowest weight"
    assert "e1" not in [e for e, _w in got], "an already-lit entry must not be duplicated"


def test_candidate_off_arm_is_empty():
    o = stub()
    o._rdl["released"] = {"p1"}
    o._rdl["by_entry"] = {"e1": ["p1"]}
    o._rdl_candidates = types.MethodType(tether.Agent._rdl_candidates, o)
    was = tether._RDL_CANDIDATES
    try:
        tether._RDL_CANDIDATES = False
        assert o._rdl_candidates([]) == [], "OFF arm changed behaviour"
    finally:
        tether._RDL_CANDIDATES = was


def test_translate_is_an_exact_provenanced_lookup():
    import rdl_translate
    mapping = {"space": {"target": "space", "source": "grammar.json substrate"},
               "see": {"target": "SEE", "source": "grammar.py HEADS"}}
    targets, unmapped = rdl_translate.translate("state asks for space and SEE", mapping,
                                                {"space", "SEE"})
    assert targets == ["SEE", "space"], (targets, unmapped)
    assert set(unmapped) == {"and", "asks", "for", "state"}, unmapped
    assert rdl_translate.self_check(), "the shipped map must be fully provenanced"


def test_translated_targets_are_candidates_and_unmapped_are_recorded():
    o = stub()
    logged = []
    o.led = types.SimpleNamespace(record=lambda *a, **k: logged.append((a, k)))
    o._rdl["released"] = {"p4"}
    o._rdl["by_entry"] = {}
    o._rdl["preloads"] = {"p4": types.SimpleNamespace(
        pid="p4", tier=4, stage="core_rule", text="state asks for space and SEE",
        source={"corpus": "cards", "parser": "rdl_parse"})}
    o._rdl["token_map"] = {"space": {"target": "space", "source": "grammar.json substrate"},
                           "see": {"target": "SEE", "source": "grammar.py HEADS"}}
    o._rdl["known"] = {"space", "SEE"}
    o._rdl["translated"] = {}
    o._rdl_candidates = types.MethodType(tether.Agent._rdl_candidates, o)
    got = o._rdl_candidates([])
    assert ("space", 0.0) in got and ("SEE", 0.0) in got, got
    assert any(a[-1] == "rdl_untranslatable" for a, _k in logged), logged
    assert o._rdl["translated"]["p4"][1], "unmapped tokens must be recorded"


def test_translate_off_arm_is_empty():
    o = stub()
    o._rdl["released"] = {"p4"}
    o._rdl["by_entry"] = {}
    o._rdl["preloads"] = {"p4": types.SimpleNamespace(pid="p4", tier=4, text="space")}
    o._rdl["token_map"] = {"space": {"target": "space", "source": "x"}}
    o._rdl["known"] = {"space"}
    o._rdl["translated"] = {}
    o._rdl_candidates = types.MethodType(tether.Agent._rdl_candidates, o)
    was = tether._RDL_TRANSLATE
    try:
        tether._RDL_TRANSLATE = False
        assert o._rdl_candidates([]) == [], "OFF arm changed behaviour"
    finally:
        tether._RDL_TRANSLATE = was


def test_off_arm_restores_the_old_exact_equal_condition():
    o = stub()
    was = tether._RDL_OFFER_ANY
    keyed = [(((0,), (0,), ()), (0, 1), ("e1", 1.0))]
    try:
        tether._RDL_OFFER_ANY = False
        o._rdl_offers(keyed, [keyed[0][2]], "s0")
        assert o.rows == [], "OFF arm changed behaviour"
    finally:
        tether._RDL_OFFER_ANY = was

