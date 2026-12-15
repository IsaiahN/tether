"""WATSON 161: a residual series persists through non-observation, dies on evidence.

  H1  a slot the habitat still lists, unreadable this cycle -> the series is KEPT
  H2  a slot the habitat no longer lists -> the series is POPPED (the old ruling intact)
  H3  operand-unreadable -> kept even when the slot is not listed (the existing rule)
  H4  OFF arm -> popped, exactly as before
Must fail on the code before the change: `_series_keep` did not exist.

Seconds.
    python tests/test_series_hold.py
"""
from __future__ import annotations

import os
import sys
import types

os.environ.setdefault("TETHER_AGENT_SEED", "0")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tether  # noqa: E402


def stub(listed):
    ag = types.SimpleNamespace()
    ag.env = types.SimpleNamespace(slots=lambda: list(listed))
    ag._series_keep = types.MethodType(tether.Agent._series_keep, ag)
    return ag


def main() -> int:
    ag = stub(["o1.col", "o2.col"])
    assert ag._series_keep("o1.col", "unbound") is True          # H1
    assert ag._series_keep("o9.col", "unbound") is False         # H2
    assert ag._series_keep("o9.col", "operand-unreadable") is True  # H3
    was = tether._SERIES_HOLD
    try:
        tether._SERIES_HOLD = False
        assert ag._series_keep("o1.col", "unbound") is False     # H4
        assert ag._series_keep("o1.col", "operand-unreadable") is True
    finally:
        tether._SERIES_HOLD = was
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
