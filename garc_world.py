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

import numpy as np

import arc_atoms
import arc_percept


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
        self._actions: list[str] = []
        self._atoms = arc_atoms.three_spaces([]) if False else None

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
        return self._obs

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
        if self._atoms is None:
            self._atoms = arc_atoms.three_spaces([])
        return list(self._atoms)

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
