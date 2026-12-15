"""THE GARC HABITAT, AS AN INTERFACE TO THE SAME AGENT (WATSON 158).

This is not a second loop. It implements the environment protocol `tether.Agent` already uses
(`observe`, `slots`, `slot_owner`, `atoms`, `step`, `actions`, ...), so the one agent plays a
browser game exactly as it plays an ARC board. Only the I/O differs: the screen arrives as RGB
pixels and the actions are tools (click, press_key, sequence, wait).

  - the screen is decoded to a grid of COLOUR INDICES by a table assigned on first sight, so a
    colour keeps its index across frames (a recolour is a changed reading, not a new object);
  - objects, their attributes and their identity across frames come from `arc_percept`, the
    same decomposition the ARC path uses -- permanence by overlap, death only on evidence;
  - nothing here knows a game's id, title or genre, and no score is read: the ground is the
    gateway's.
"""
from __future__ import annotations

from typing import Any

import numpy as np

import arc_atoms
import arc_percept
import arc_predict


def screen_grid(image) -> np.ndarray | None:
    """RGB uint8 frame -> 2-D int grid of colour indices, or None. The index table is the
    caller's: `_Colours` below keeps it stable across frames."""
    if image is None:
        return None
    a = np.asarray(image)
    if a.ndim != 3 or a.shape[-1] < 3:
        return None
    return a[..., :3]


class _Colours:
    """Stable RGB -> index table for one run: a colour met again keeps its index, so an object
    that changes colour changes a READING rather than becoming a different value."""

    def __init__(self) -> None:
        self.table: dict[tuple, int] = {}

    def __call__(self, rgb: np.ndarray) -> np.ndarray:
        flat = rgb.reshape(-1, 3)
        out = np.empty(len(flat), dtype=np.int64)
        for i, px in enumerate(flat):
            key = (int(px[0]), int(px[1]), int(px[2]))
            idx = self.table.get(key)
            if idx is None:
                idx = len(self.table)
                self.table[key] = idx
            out[i] = idx
        return out.reshape(rgb.shape[:2])


class GARCWorld:
    """The browser game as the agent's habitat. `obs` is one gga Observation (or anything with
    `.image`, `.info`, `.elapsed_s`); `send(tool, params)` is the reply door."""

    def __init__(self, send=None) -> None:
        self._send = send
        self._colours = _Colours()
        self._objects = arc_percept.Objects()
        self._board: np.ndarray | None = None
        self._obs: dict[str, int] = {}
        self._alpha_max: dict[str, int] = {}
        self._actions: list[str] = []
        self._atoms = None

    # -- perception -------------------------------------------------------------------------
    def see(self, obs) -> dict[str, int]:
        """One frame in: decode, keep colour indices stable, decompose objects. Returns the
        VALUES-ONLY readings, the same shape `ArcWorld.observe` returns."""
        rgb = screen_grid(getattr(obs, "image", None))
        if rgb is None:
            for f in (getattr(obs, "frames", None) or ()):
                img = f.get("jpeg") if isinstance(f, dict) else getattr(f, "image", None)
                rgb = screen_grid(img)
                if rgb is not None:
                    break
        if rgb is None:
            return self._obs
        self._board = self._colours(rgb)
        self._objects(self._board)
        self._obs = {name: int(v) for name, v in self._reads().items() if isinstance(v, int)}
        for name, v in self._obs.items():
            if v + 1 > self._alpha_max.get(name, 0):
                self._alpha_max[name] = v + 1      # the observed range, never narrower
        return self._obs

    def alphabet(self) -> dict[str, int]:
        """PER SLOT: the observed value range plus one, at least 2. The SIZE is the domain's and
        the loop only compares, so this declares what was seen rather than what could be: a
        larger alphabet lengthens a bet's code and can never hide a value, which is the safe
        direction when the board's range is not itself published."""
        return {s: max(2, self._alpha_max.get(s, 2)) for s in self.slots()}

    def _reads(self) -> dict:
        out: dict = {}
        for owner, o in self._objects.tracked.items():
            for attr, v in o.items():
                out[f"{owner}.{attr}"] = v
        return out

    def observe(self) -> dict[str, int]:
        return dict(self._obs)

    def slots(self) -> list[str]:
        return sorted(self._obs)

    def slot_owner(self) -> dict[str, str]:
        return {s: s.rsplit(".", 1)[0] for s in self.slots()}

    def board(self) -> np.ndarray | None:
        return None if self._board is None else self._board.copy()

    def atoms(self) -> list:
        """THE SAME GRAMMAR the ARC path gives the agent: PREDICT is the domain's atom set, and
        here the domain is the same one-loop agent, so it is `arc_predict.predict()` passed into
        `arc_atoms.three_spaces` exactly as `arc_holdout` does."""
        if self._atoms is None:
            self._atoms = arc_atoms.three_spaces(arc_predict.predict())
        return list(self._atoms)

    def attribute_of(self) -> dict[str, str]:
        """{slot: which attribute it holds}. The slot name is this habitat's own convention
        (object.attribute), so the world declares it and the loop never splits a name."""
        return {s: s.rsplit(".", 1)[1] for s in self.slots()}

    def locus_masks(self) -> dict[str, set]:
        """Each tracked object's cells -- the mask a per-locus reading is taken through."""
        tr = getattr(self._objects, "tracked", {}) or {}
        return {n: set(o["cells"]) for n, o in tr.items()
                if isinstance(o, dict) and "cells" in o}

    def derived(self) -> dict[str, tuple[str, ...]]:
        """No pair slots exist in this habitat yet: nothing is computed from two objects."""
        return {}

    def derive(self, state: dict, _before: dict | None = None) -> dict[str, int]:
        """The instrument applied to a predicted state: with no derived slots, the state itself."""
        return dict(state)

    def transform(self) -> Any:
        """The coarse views this board offers: None, a READING (the loop records channel_closed).
        A browser game is not a rendering of anything coarser that this habitat can see."""
        return None

    def objective(self) -> tuple[str, float]:
        """The objective as this habitat states it: stay in play, and the ground's own score is
        the only measure. No level or score field reaches the agent, so progress reads 0.0 --
        an honest zero, not a guess."""
        return "ALL(BECOME(game, continued))", 0.0

    def arrival_resolve(self, _brk: bool) -> list[dict]:
        """No arrival/break records exist for this habitat yet (the ARC path's `arrival_begin` /
        `arrival_end` machinery is not ported). Returns none, recorded rather than invented."""
        return []

    # -- acting (the interface: tools, never a game's internals) -----------------------------
    def actions(self) -> list[str]:
        return list(self._actions)

    def set_actions(self, actions) -> None:
        self._actions = [str(a) for a in (actions or ())]

    def step(self, action: str, x: int | None = None, y: int | None = None) -> None:
        if self._send is None:
            raise RuntimeError("GARCWorld.step: no reply door (send) was supplied")
        if action == "click":
            self._send("click", {"x": int(x or 0), "y": int(y or 0)})
        else:
            self._send("press_key", {"key": action})

