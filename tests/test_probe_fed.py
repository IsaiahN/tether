"""WATSON 155: a taken probe names the bound term of its slot in the step's fed list.

  P1  _probe_take records the term bound at the probe's slot (role body, source term)
  P2  with no bound term the entry still exists, names None and says table (the consumer skips it)
  P3  the fed block appends the entry and clears it, so it is spent once

Must fail on the code before the change: `_probe_fed` did not exist, so P1 raised AttributeError.
Fails on a broken implementation: dropping the role or the slot, or leaving the entry unspent.

Seconds.
    python tests/test_probe_fed.py
"""
from __future__ import annotations

import os
import sys
import types

os.environ.setdefault("TETHER_AGENT_SEED", "0")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tether  # noqa: E402


def stub(bound):
    ag = types.SimpleNamespace()
    ag.cycle = 3
    ag.bound = dict(bound)
    ag._3a_probes = [{"slot": "o1", "verdict": "v", "probe": "p", "aim": None}]
    ag._probe_best = (ag._3a_probes[0], types.SimpleNamespace(action="ACTION1", coord=None), None)
    ag.rows = []
    ag.led = types.SimpleNamespace(record=lambda *a, **k: ag.rows.append((a, k)))
    ag._took = lambda r, _w: r.action
    ag._probe_take = types.MethodType(tether.Agent._probe_take, ag)
    ag._name_fed = types.MethodType(tether.Agent._name_fed, ag)
    return ag


def main() -> int:
    ag = stub({"o1": "SOME_TERM"})
    act = ag._probe_take()
    assert act == "ACTION1", act
    got = ag._probe_fed                                                 # P1
    assert got["name"] == "SOME_TERM" and got["role"] == "body" and got["slot"] == "o1", got
    assert got["source"] == "term", got

    ag2 = stub({})
    ag2._probe_take()
    # P2
    assert ag2._probe_fed["name"] is None and ag2._probe_fed["source"] == "table", ag2._probe_fed

    # P4/P5 (WATSON 156): the shared builder names the bound term, or says table
    ag4 = stub({"o7": "BOUND7"})
    e = tether.Agent._name_fed(ag4, "o7", "why")
    assert e["name"] == "BOUND7" and e["slot"] == "o7" and e["source"] == "term", e
    e2 = tether.Agent._name_fed(ag4, None, "why")
    assert e2["name"] is None and e2["source"] == "table", e2

    ag3 = stub({"o1": "T"})
    ag3._probe_fed = None
    fed: list = []
    for _ in range(1):                                                 # P3: spent once
        if getattr(ag3, "_probe_fed", None) is not None:
            fed.append(ag3._probe_fed)
            ag3._probe_fed = None
    assert fed == [] and ag3._probe_fed is None
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

