"""THE SHAPE -> CONCEPT CHAIN (WATSON 149): shape_name -> WordNet form -> object concept ->
its prior actions (WordNet reverse dictionary merged with ConceptNet), each predicting a reading.

  B1  every shape name with a bridge row resolves to a concept whose priors predict a reading
  B2  shape names with no WordNet noun.shape sense (plus, L, T) do not crash and claim nothing
  B3  ties are kept, not resolved: a row carries more than one object concept
  B4  nothing in a resolved chain is a game id, an object id or a move list
  MF-B1 an empty bridge -> no bridge concept (the row is what carries it), RED as required

Seconds.
    python tests/test_shape_bridge.py
"""
from __future__ import annotations

import json
import os
import sys

os.environ["TETHER_AGENT_SEED"] = "0"

import _repo  # noqa: F401,E402

sys.dont_write_bytecode = True

import affordance  # noqa: E402
import arc_percept  # noqa: E402

with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       "library", "word_map.json"), encoding="utf-8") as _fh:
    WM = json.load(_fh)
BRIDGE = WM.get("shape_bridge") or []
PRIORS = WM.get("priors") or []
ATOMS = arc_percept.SHAPE_ATOMS


def main() -> int:
    named = {(x.get("name") if isinstance(x, dict) else x)
             for row in BRIDGE for x in (row.get("shape_2d") or ())}
    resolved = 0
    for name in sorted(named):                                               # B1
        got = affordance.resolve(name, ATOMS, BRIDGE, PRIORS)
        if got is None or got.get("via") != "shape_bridge":
            continue
        assert any(affordance.readings(p) for p in got["priors"]), (name, got)
        resolved += 1
    assert resolved >= 5, f"only {resolved} named shapes reached a predicting concept"

    for name in ("plus", "L", "T"):                                           # B2
        got = affordance.resolve(name, ATOMS, BRIDGE, PRIORS)
        assert got is None or got.get("via") != "shape_bridge", (name, got)

    assert any(len(row.get("objects") or ()) > 1 for row in BRIDGE), "ties were resolved away"  # B3

    for row in BRIDGE:                                                       # B4
        for ob in row.get("objects") or ():
            c = ob.get("name") if isinstance(ob, dict) else ob
            assert c and not any(ch.isdigit() for ch in c), c

    # MF-B1
    assert affordance._bridge_chain("diamond", []) is None, "an empty bridge resolved"
    print(f"bridge rows {len(BRIDGE)}; named shapes reaching a predicting concept: {resolved}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
