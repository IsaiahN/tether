"""THE GARC HABITAT, AS AN INTERFACE TO THE SAME AGENT (WATSON 158).

This is not a second loop. It implements the environment protocol `tether.Agent` already uses
(`observe`, `slots`, `slot_owner`, `atoms`, `step`, `actions`, ...), so the one agent plays a
browser game exactly as it plays an ARC board. Only the I/O differs: the screen arrives as RGB
pixels and the actions are tools (click, press_key, sequence, wait).

  - the screen is decoded to a grid of COLOUR INDICES by a table assigned on first sight, so a
    colour keeps its index across frames (a recolour is a changed reading, not a new object);
  - objects, their attributes and their identity across frames come from `arc_percept`, the
    same decomposition the ARC path uses -- permanence by overlap, death only on evidence;
  - nothing here knows a game's id, title or genre; the only score it reads is the counter
    the screen itself prints, published as a `screen.*` perception slot (WATSON 171) -- the
    gateway's pooled scalar still never reaches a decision.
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
    `.image`, `.info`, `.elapsed_s`).

    The harness is ASYNC (the frame a press produced arrives next turn), while the core loop
    reads before/after inside one step. So this world keeps a presentation queue (WATSON 171):
    `see_pending` queues the arriving frame decoded; `observe` returns the PRESENTED frame;
    `step` records the press and presents the queued frame, so the core's perceive pairs
    (presented-before, press, queued-after) correctly on its closing replay. `see` keeps the
    old synchronous meaning (queue + present at once) for direct drivers and tests.
    `screen_reader(rgb) -> text`, when supplied, is read every third arriving frame and its
    labelled/bare counters publish as `screen.*` slots (perception, never a decision)."""

    def __init__(self, send=None, screen_reader=None) -> None:
        self._send = send
        self._screen_reader = screen_reader
        self._colours = _Colours()
        self._objects = arc_percept.Objects()
        self._board: np.ndarray | None = None
        self._obs: dict[str, int] = {}
        self._alpha_max: dict[str, int] = {}
        self._actions: list[str] = []
        self._atoms = None
        self._pending_board: np.ndarray | None = None
        self._presented: bool = False
        self._sees: int = 0
        self._screen_last: dict[str, int] = {}
        self.sent: list = []          # every press the core asked this world to make, in order

    def reset(self) -> None:
        """A new game: perception starts cold (the colour table and tracks do not cross)."""
        self._colours = _Colours()
        self._objects = arc_percept.Objects()
        self._board = self._pending_board = None
        self._obs, self._screen_last = {}, {}
        self._presented, self._sees = False, 0
        self.sent = []

    # -- perception -------------------------------------------------------------------------
    @staticmethod
    def _to_rgb(img):
        """One harness frame -> RGB ndarray or None. The harness hands JPEG BYTES (the async
        pilot's bug: bytes decoded to nothing, so nothing presented -- WATSON 171 U6); ndarrays
        and PIL images pass through `screen_grid` as before."""
        if img is None:
            return None
        if isinstance(img, (bytes, bytearray, memoryview)):
            try:
                import io

                from PIL import Image
                with Image.open(io.BytesIO(bytes(img))) as im:
                    return np.asarray(im.convert("RGB"))
            except Exception:
                return None
        return screen_grid(img)

    def _decode(self, obs):
        candidates = [getattr(obs, "image", None)]
        for f in (getattr(obs, "frames", None) or ()):
            if isinstance(f, (tuple, list)):            # protocol frames: (elapsed_s, jpeg)
                candidates.append(f[-1] if f else None)
            elif isinstance(f, dict):
                candidates.append(f.get("jpeg") or f.get("image"))
            else:
                candidates.append(getattr(f, "image", None) or getattr(f, "jpeg", None))
        for img in candidates:
            rgb = self._to_rgb(img)
            if rgb is not None:
                return rgb
        return None

    @staticmethod
    def _coarsen(rgb):
        """Bound the board before decomposition (Q2's first piece, measured): quantize
        colours to 32-wide bands (JPEG noise and gradients merge; distinct colours <= 512),
        then centre-sample every 4th pixel. A 640x640 frame becomes at most 160x160 cells --
        the slot count is structurally bounded where the full-resolution board presented
        645,073 slots on a real frame (a 45,693 s close step)."""
        q = ((rgb.astype(np.int32) // 32) * 32 + 16).clip(0, 255).astype(np.uint8)
        return np.ascontiguousarray(q[2::4, 2::4])

    def _queue(self, obs) -> bool:
        rgb = self._decode(obs)
        if rgb is None:
            return False
        self._pending_board = self._colours(self._coarsen(rgb))
        self._sees += 1
        if self._screen_reader is not None and self._sees % 3 == 1:
            try:
                text = self._screen_reader(rgb) or ""
            except Exception:
                text = ""
            import ocr_read
            counters = ocr_read.parse_counters(text)
            score = ocr_read.parse_counter(text)
            if score is not None:
                counters["score"] = score
            for k in ("score", "health"):
                if k in counters:
                    self._screen_last[k] = int(counters[k])
            if text.strip():
                # screen.starter: the key the screen names to start, as index+1 over the
                # advertised actions (0 = none named). Perception only -- whether the agent
                # uses it is the core loop's business (Q2), never this world's.
                starter = ocr_read.parse_starter(text)
                offered = self._actions or ["ArrowLeft", "ArrowRight", "ArrowUp",
                                            "ArrowDown", "Space", "Enter"]
                self._screen_last["starter"] = offered.index(starter) + 1 \
                    if starter in offered else 0
        return True

    def present_pending(self) -> bool:
        """Present the queued frame: decompose it (the tracker advances once, in frame order)
        and publish its readings, screen counters included."""
        if self._pending_board is None:
            return False
        self._board = self._pending_board
        self._pending_board = None
        self._objects(self._board)
        self._obs = {name: int(v) for name, v in self._reads().items() if isinstance(v, int)}
        for k, v in self._screen_last.items():
            self._obs[f"screen.{k}"] = int(v)
        for name, v in self._obs.items():
            if v + 1 > self._alpha_max.get(name, 0):
                self._alpha_max[name] = v + 1      # the observed range, never narrower
        self._presented = True
        return True

    def see_pending(self, obs) -> bool:
        """Queue one arriving frame without presenting it (the async runner's half)."""
        return self._queue(obs)

    def see(self, obs) -> dict[str, int]:
        """One frame in, presented at once (the synchronous drivers' and tests' meaning):
        decode, keep colour indices stable, decompose objects. Returns the VALUES-ONLY
        readings, the same shape `ArcWorld.observe` returns."""
        self._queue(obs)
        self.present_pending()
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
        """The objective as this habitat states it: stay in play. No level field reaches the
        agent (the screen's own counter is a perception slot, not a level), so progress reads
        0.0 -- an honest zero, not a guess."""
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
        """Record the press the core asked for, forward it on the reply door when one was
        supplied (a synchronous driver), and present the queued frame -- in the async runner
        that queued frame is this press's outcome, read by perceive as its `after`."""
        self.sent.append((action, x, y))
        if self._send is not None:
            if action == "click":
                self._send("click", {"x": int(x or 0), "y": int(y or 0)})
            else:
                self._send("press_key", {"key": action})
        self.present_pending()

