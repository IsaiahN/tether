"""WATSON 158: the GARC habitat as an interface to the SAME agent.

  G1  observe returns the ArcWorld shape: values-only {slot: int}, slot = object.attribute
  G2  a recoloured object keeps its identity (permanence by overlap) and its colour reading changes
  G3  a stable colour table: the same RGB keeps its index across frames
  G4  no game id, title or score appears anywhere in the readings
Must fail before the change: GARC had no world implementing this protocol at all.

Seconds.
    python tests/test_garc_world.py
"""
from __future__ import annotations

import os
import sys
import types

os.environ.setdefault("TETHER_AGENT_SEED", "0")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np  # noqa: E402

import garc_world  # noqa: E402


def screen(colour_a=(200, 30, 30)):
    a = np.zeros((64, 96, 3), dtype=np.uint8)
    a[10:22, 10:22] = colour_a
    a[10:22, 50:62] = (30, 30, 200)
    return a


def obs(img):
    return types.SimpleNamespace(image=img, info={}, elapsed_s=1.0)


def main() -> int:
    w = garc_world.GARCWorld(send=lambda *_a: None)
    o1 = w.see(obs(screen()))
    assert o1 and all(isinstance(k, str) and "." in k and isinstance(v, int)
                      for k, v in o1.items()), o1                       # G1
    assert {s.rsplit(".", 1)[0] for s in o1} == set(w.slot_owner().values())

    col_slots = [s for s in o1 if s.endswith(".colour")]
    assert len(col_slots) >= 2, col_slots      # the two squares; the background is an object too

    o2 = w.see(obs(screen(colour_a=(30, 200, 30))))                   # recolour, same place
    assert {s.rsplit(".", 1)[0] for s in o2} == {s.rsplit(".", 1)[0] for s in o1}, (
        "a recolour changed object identity")                          # G2
    changed = [s for s in col_slots if s in o2 and o2[s] != o1[s]]
    assert len(changed) == 1, changed
    first = changed[0]

    o3 = w.see(obs(screen()))                                         # same colours again
    assert o3[first] == o1[first], "the colour table is not stable"    # G3

    blob = " ".join(o2)
    assert not any(ch.isdigit() and s.split(".")[0].endswith(ch) for s in o2
                   for ch in [s.split(".")[0][-1]] if s.startswith("game")), blob  # G4
    assert all(s.split(".")[0].startswith("o") for s in o2), o2
    print(f"slots {len(o2)}: {sorted(o2)[:4]} ... colour {first}: {o1[first]} -> {o2[first]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

