"""The Tether one-loop agent on GARC's pixel-and-tools interface (WATSON 92).

Standalone and importable WITHOUT the gga package: it returns plain dicts
{"tool": ..., "params": ...}. `agent.py` wraps those in gga.protocol.Action.

Nothing here knows a game's id, title or genre. The only inputs are the frame
pixels, the brief's own controls text, the tool schemas, and the frame that
follows our last action. That is the whole habitat (Fig 11).
"""
from __future__ import annotations

import io
import json
import os
import re
from collections import defaultdict

import numpy as np

# Only keys a game brief plausibly names as a CONTROL. Ambiguous words like "Home", "End" or
# "Tab" were matched out of ordinary prose ("Fly home through") and crowded out real controls
# (WATSON 111), so they are no longer parsed from text.
_NAMED = (
    "ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space", "Enter", "Escape",
    "Shift", "Control", "Alt",
)
_SIMPLE = tuple("abcdefghijklmnopqrstuvwxyz0123456789")
_FALLBACK_KEYS = ("ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space", "Enter")
# WATSON 119: only methods cross games, never recordings. A method is a CONTROL-KIND that paid on
# a previous board, with the object/position dropped; the new board must re-verify it by its own
# frame change. OFF is byte-identical to the old per-game reset.
_METHOD_CARRY = os.environ.get('TETHER_GARC_METHOD_CARRY', '1') == '1'
# WATSON 124 was WITHDRAWN (WATSON 129): a flat residual is a filter, never a verdict. Refuse the
# ROUTE in its context, never the actuator kind globally, and re-engage rather than skip.
# WATSON 147: the membrane across RUNS. Method rates are the only thing allowed to cross (Fig 4
# :773), they are kind-level (no object, no position, no game id), and the new board re-verifies
# each one by its own frame change. Unset path: nothing is loaded or saved, byte-identical.
_METHODS_PATH = os.environ.get('TETHER_GARC_METHODS_PATH', '')
_METHOD_KINDS = ('arrow', 'activate', 'letter', '@click')


def frame(img) -> np.ndarray | None:
    """Decode obs.image / obs.frames into uint8 HxWx3. Bytes, PIL image and ndarray all pass."""
    if img is None:
        return None
    if isinstance(img, np.ndarray):
        a = img
    else:
        try:
            from PIL import Image
            if isinstance(img, (bytes, bytearray, memoryview)):
                img = Image.open(io.BytesIO(bytes(img)))
            a = np.asarray(img.convert("RGB") if hasattr(img, "convert") else img)
        except Exception:
            return None
    if a.ndim == 2:
        a = np.stack((a,) * 3, axis=-1)
    if a.ndim != 3 or a.shape[-1] not in (3, 4):
        return None
    a = np.ascontiguousarray(a[..., :3])
    return a.astype(np.uint8, copy=False)


def regions(before: np.ndarray, after: np.ndarray, cell: int = 16) -> list[dict]:
    """The residual, INDEXED BY REGION, never averaged over the screen (Fig 1)."""
    if before is None or after is None or before.shape != after.shape:
        return []
    h, w = before.shape[:2]
    if h < cell or w < cell:
        return []
    gh, gw = h // cell, w // cell
    a = before[: gh * cell, : gw * cell].reshape(gh, cell, gw, cell, 3)
    b = after[: gh * cell, : gw * cell].reshape(gh, cell, gw, cell, 3)
    hit = np.abs(a.astype(np.int16) - b.astype(np.int16)).max(axis=4) > 24
    counts = hit.sum(axis=(1, 3))
    out = []
    for y, x in zip(*np.where(counts > 0), strict=True):
        out.append({"gx": int(x), "gy": int(y), "n": int(counts[y, x]),
                    "kind": "upper" if y < gh // 2 else "lower"})
    return out


_KEY_ALIASES = {"space": "Space", "enter": "Enter", "esc": "Escape",
                "ctrl": "Control", "shift": "Shift", "alt": "Alt"}


def _norm_key(key: str) -> str:
    """The harness's own key spelling (gga/protocol.py:normalize_key): 'A' -> 'a'."""
    s = str(key).strip()
    if s in _KEY_ALIASES:
        return _KEY_ALIASES[s]
    if s.lower().startswith("arrow") and len(s) > 5:
        return "Arrow" + s[5:].capitalize()
    return s.lower() if len(s) == 1 else s


def controls_keys(brief) -> list[str]:
    """Enumerate the controls the brief actually ADVERTISES; no per-game policy."""
    text = ""
    if isinstance(brief, dict):
        for k in ("controls", "description", "keys"):
            v = brief.get(k)
            if isinstance(v, str):
                text += " " + v
            elif isinstance(v, (list, tuple)):
                text += " " + " ".join(str(x) for x in v)
    elif brief:
        text = str(brief)
    found = []
    for k in _NAMED:
        if re.search(r"\b" + re.escape(k) + r"\b", text, flags=re.I) and k not in found:
            found.append(k)
    # Explicit control tokens only: "WASD" and "arrow keys" name sets of movement keys; single
    # letters in prose (the article "a", "'s") do not (WATSON 111).
    if re.search(r"\bWASD\b", text, flags=re.I):
        for k in ("W", "A", "S", "D"):
            if k not in found:
                found.append(k)
    if re.search(r"arrow\s+keys?", text, flags=re.I):
        for k in ("ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"):
            if k not in found:
                found.append(k)
    if re.search(r"\b(click|mouse|left.click|right.click)\b", text, flags=re.I):
        found.append("@click")
    return found or list(_FALLBACK_KEYS)


class PixelAgent:
    """One loop: perceive · bet · be wrong · mint · promote · act, per decision."""

    def __init__(self, cell: int = 16):
        self.cell = cell
        self.aff: dict = defaultdict(lambda: {"tried": 0, "moved": 0, "refused": 0})
        self.prev: np.ndarray | None = None
        self.last: dict | None = None
        self.game: int = 0
        self.step_no: int = 0
        self.receipts: list[dict] = []
        self.keys: list[str] = list(_FALLBACK_KEYS)
        self.width = self.height = 0
        self.idle: int = 0
        # the membrane: per-kind method rates, compressed (no object ids, no positions)
        self.methods: dict = defaultdict(lambda: {"tried": 0, "moved": 0})
        for kind, rates in self._load_methods().items():
            self.methods[kind].update(rates)

    def _load_methods(self) -> dict:
        """The carried method rates, kind-level only; an unreadable or absent file carries nothing."""
        if not _METHODS_PATH or not os.path.exists(_METHODS_PATH):
            return {}
        try:
            with open(_METHODS_PATH, encoding='utf-8') as fh:
                data = json.load(fh)
        except (OSError, ValueError):
            return {}
        if not isinstance(data, dict):
            return {}
        return {k: {"tried": int(v.get("tried", 0)), "moved": int(v.get("moved", 0))}
                for k, v in data.items() if k in _METHOD_KINDS and isinstance(v, dict)}

    def _save_methods(self) -> None:
        """Write ONLY the bounded kind rates, atomically; never an object, position or game id."""
        if not _METHODS_PATH:
            return
        data = {k: {"tried": int(v["tried"]), "moved": int(v["moved"])}
                for k, v in self.methods.items() if k in _METHOD_KINDS}
        try:
            tmp = _METHODS_PATH + '.tmp'
            with open(tmp, 'w', encoding='utf-8') as fh:
                json.dump(data, fh, sort_keys=True)
            os.replace(tmp, _METHODS_PATH)
        except OSError:
            pass

    @staticmethod
    def _kind(key: str) -> str:
        """The coarser description that can cross: direction, tap, or a click's position kind."""
        if key.startswith("@click:"):
            return "@click"
        if key.startswith("Arrow"):
            return "arrow"
        if key in ("Space", "Enter"):
            return "activate"
        return "letter"

    def new_game(self, obs=None):
        """The board expands; a carried METHOD is a head start, not a recording (Fig 4)."""
        self._save_methods()          # the finished game's kind rates cross to the next board
        self.aff = defaultdict(lambda: {"tried": 0, "moved": 0, "refused": 0})
        self.prev = self.last = None
        self.game += 1
        self.step_no = 0
        self.receipts = []
        self.idle = 0
        info = getattr(obs, "info", None) if obs is not None else None
        self.keys = controls_keys(info)
        self.width = int((info or {}).get("width", 0)) if isinstance(info, dict) else 0
        self.height = int((info or {}).get("height", 0)) if isinstance(info, dict) else 0
        # A brief that says "Click Play" names an affordance at a POSITION, not at screen centre
        # (WATSON 108). Expand it into a coarse grid: each position is its own untried candidate,
        # and the next frame decides which click paid. No game id, no answer encoded.
        if "@click" in self.keys:
            self.keys.remove("@click")
            self.keys.extend(f"@click:{gx},{gy}" for gx in range(5) for gy in range(4))

    def _spec(self, tools, name):
        for t in tools or ():
            n = getattr(t, "name", None) or getattr(t, "tool", None)
            if n == name or (isinstance(t, dict) and t.get("name") == name):
                return t
        return None

    def _params(self, tools, name, want, width, height):
        """Fill the tool's OWN schema, so a schema change is read rather than guessed."""
        spec = self._spec(tools, name)
        schema = {}
        if spec is not None:
            if isinstance(spec, dict):
                schema = spec.get("schema") or spec.get("inputSchema") or {}
            else:
                schema = (getattr(spec, "schema", None) or getattr(spec, "input_schema", None)
                          or getattr(spec, "json_schema", None) or {})
        props = schema.get("properties", {}) if isinstance(schema, dict) else {}
        default = {"x": width // 2 or 320, "y": height // 2 or 240,
                   "key": want, "keys": [want], "duration_ms": 100, "duration": 100,
                   "button": "left", "steps": 5, "dx": 0, "dy": 0, "amount": 1}
        p = {}
        for k in props:
            p[k] = default.get(k, want if "key" in k else default.get(k.split("_")[0], 0))
        if not props:  # no schema in the fixture: the documented minimal params
            p = {"key": want} if name in ("press_key", "key_down", "key_up") else (
                {"keys": [want]} if name == "hold_keys" else
                {"x": width // 2 or 320, "y": height // 2 or 240} if name in ("click", "move") else {})
        return p

    def _read_effect(self, before, after):
        """One press's cause-and-effect receipt: did it move any region?"""
        rs = regions(before, after, self.cell)
        moved = sum(r["n"] for r in rs)
        # baseline motion: the last pair before the press, so an animated screen cannot fool it
        base = getattr(self, "_base", 0)
        return moved, base, rs

    def step(self, obs, tools=()):  # noqa: ARG002  the interface supplies tools; the brief names the keys
        elapsed = float(getattr(obs, "elapsed_s", 0.0) or 0.0)
        # F3: elapsed_s is game seconds since THIS game's start and starts again near 0 when the
        # same Agent is handed the next game (gga/protocol.py). A threshold conflates a new game
        # with an early step in the current one and wipes the book every step under 0.5 s. Read the
        # context-key change instead: the clock going backwards, or no previous frame at all.
        boundary = self.prev is None or elapsed < getattr(self, "_last_elapsed", elapsed)
        self._last_elapsed = elapsed
        if boundary:
            self.new_game(obs)
        self.step_no += 1
        base = getattr(self, "_base", 0)
        cur = frame(getattr(obs, "image", None))
        if cur is None:
            for f in (getattr(obs, "frames", None) or ()):  # a decision point with no image yet
                cur = frame(f)
                if cur is not None:
                    break
        # BASELINE IS THE PREVIOUS INTERVAL, not this one. Computing it from (prev, cur) and then
        # crediting the effect of (last.before, cur) compares the SAME frame pair twice, so the
        # credit can never fire (WATSON 97: 73/73 receipts had moved == baseline).
        base = getattr(self, "_base", 0)
        if cur is not None and self.prev is not None:
            self._base = sum(r["n"] for r in regions(self.prev, cur, self.cell))
        # close the previous bet: credit the key that moved more than the interval BEFORE it
        if self.last is not None and cur is not None:
            want = self.last["want"]
            moved, _same, rs = self._read_effect(self.last["before"], cur)
            row = self.aff[(self.game, want)]
            row["tried"] += 1
            hit = int(moved > base + 8)
            row["moved"] += hit
            if _METHOD_CARRY:
                # compress the success to its kind: the position/object is thrown away, which is
                # what makes the result reapplicable on a board whose objects are different.
                m = self.methods[self._kind(want)]
                m["tried"] += 1
                m["moved"] += hit
                if _METHODS_PATH and self.step_no % 25 == 0:
                    self._save_methods()
            self.receipts.append({"cycle": self.step_no - 1, "key": want, "moved": moved,
                                  "baseline": base, "regions": len(rs),
                                  "credited": bool(moved > base + 8)})
            if len(self.receipts) > 400:
                self.receipts.pop(0)
        self.prev = cur

        # The harness reports BOTH: `held` is a TOP-LEVEL observation field (gga/gateway.py:93-95),
        # while last_action carries only ok/error/dropped/etc (protocol.py:130-149) -- it has NO
        # `program`. WATSON 104 read last_action['program'] and its fixture supplied that synthetic
        # field, so the check matched nothing in the real harness (Ouroboros: "instruments that lie").
        # A refused key must not earn a credit; a held key must not be stacked again (Fig 1/Fig 11).
        la = getattr(obs, 'last_action', None) or {}
        held = {_norm_key(k) for k in ((getattr(obs, 'held', None) or {}).get('keys') or ())}
        if (la.get('ok') is False or la.get('dropped')) and self.last is not None:
            row = self.aff[(self.game, self.last['want'])]
            row['refused'] += 1
            row['moved'] = max(0, row['moved'] - 1)

        # BET: untried controls first; then the ones with the best observed hit rate.
        untried = [k for k in self.keys if self.aff[(self.game, k)]["tried"] == 0]
        def rank(k):
            r = self.aff[(self.game, k)]
            local = (r["moved"] - r["refused"]) / max(1, r["tried"])
            # a carried method is a HEAD START on a board where this control is still untried:
            # it is re-verified here by the same ground check as everything else (Fig 4 :775).
            if _METHOD_CARRY and r["tried"] == 0:
                m = self.methods[self._kind(k)]
                local += 0.5 * m["moved"] / max(1, m["tried"])
            return -local
        # F1 (WATSON 131): the ranking must be CONSUMED. It used to be computed and then ignored
        # (free came from self.keys in brief order, scored was read only as `not scored`), so no
        # credit and no carried method could ever change a pick. Iterate the ranked order instead.
        scored = sorted(self.keys, key=rank)
        free = [k for k in scored if _norm_key(k) not in held]
        if not free:
            # Every candidate is held. Restore contact rather than stack a held key or give up:
            # `wait(release_inputs=True)` releases the program's held state (protocol.py:432-435).
            self.last = None
            return {"tool": "wait", "params": {"duration_ms": 50, "release_inputs": True},
                    "reason": {"residual": base, "key": "-", "untried": 0, "game": self.game,
                               "reason": "all controls held; release, do not stack"}}
        free_untried = [k for k in untried if k in free]
        want = (free_untried[0] if free_untried and (self.idle % 3 == 0 or not scored)
                else (free[0] if free else "Space"))
        # a key that never moved anything after several trials is set aside, not deleted (Fig 6)
        if self.aff[(self.game, want)]["tried"] >= 4 and self.aff[(self.game, want)]["moved"] == 0:
            self.idle += 1
            want = next((k for k in scored if _norm_key(k) not in held
                         and self.aff[(self.game, k)]["moved"] > 0), want)

        # The starter's exact protocol: a hold until the next turn for keys, or a click at the
        # viewport coordinate. `sequence` is the tether routine algebra on GARC's side.
        if want.startswith("@click:"):
            gx, gy = (int(v) for v in want.split(":", 1)[1].split(","))
            w, h = self.width or 1600, self.height or 1000
            tool = "click"
            params = {"x": round((gx + 0.5) * (w - 1) / 5),
                      "y": round((gy + 0.5) * (h - 1) / 4)}
        else:
            tool = "sequence"
            params = {"steps": [{"keys": [], "duration_ms": 50},
                                {"keys": [want], "duration_ms": 0}]}
        self.last = {"want": want, "before": cur, "tool": tool}
        return {"tool": tool, "params": params, "reason": {
            "residual": base, "key": want, "untried": len(untried), "game": self.game}}
