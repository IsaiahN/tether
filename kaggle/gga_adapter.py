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
# WATSON 165/166: the screen's own words are a perception channel. The Observation carries no
# score field (protocol.py:101-139), so the counter the game itself renders is read off the
# pixels, and a starter instruction the screen itself prints ("press space to start") is a
# candidate intention while it stands. Generic words only: no game id, no title, no goal handed
# over. OFF, or no OCR engine importable, abstains: byte-identical to the old loop.
_SCREEN_READ = os.environ.get('TETHER_GARC_SCREEN_READ', '1') == '1'
_SCREEN_MIN_CONF = 0.5        # a declared convention (Fig 10), as in ocr_read.py
_COUNTER_LABELS = ("score", "health", "points", "lives")
_STARTER_WORD = {"space": "Space", "enter": "Enter", "return": "Enter"}


def parse_counters(text: str) -> dict:
    """Labelled numbers the screen prints ('Score: 12'), first per label. 'Highscore' is not
    'score': the announcer's number is not the player's counter."""
    out: dict = {}
    for m in re.finditer(r"\b(score|health|points|lives)\b[^\d]{0,4}(\d+)",
                         str(text), flags=re.I):
        out.setdefault(m.group(1).lower(), int(m.group(2)))
    return out


# WATSON 169: the counter is also CONSUMED. In play the screen shows a bare number with no
# label (the labelled "Score:" appears only on the title screen), so the smallest plausible
# counter line is taken as the score. A press under which the counter rises earns scored
# credit beside the pixel-motion credit, and the ranking reads both. Same arm family as the
# screen read; OFF is byte-identical to WATSON 166 behaviour.
_COUNTER_USE = os.environ.get('TETHER_GARC_COUNTER_USE', '1') == '1'


def parse_counter(text: str, bare=None):
    """The player's score counter: a labelled 'Score:' wins; otherwise the smallest bare
    number a screen shows (the in-play HUD). 'Highscore' is never the player's counter."""
    labelled = parse_counters(text)
    if "score" in labelled:
        return labelled["score"]
    if bare is not None:
        return bare
    nums = [int(m) for m in re.findall(r"\b\d{1,6}\b", str(text))]
    return min(nums) if nums else None


def parse_starter(text: str):
    """The key a screen names to start ('press space to start'), or None. Generic syntax only."""
    m = re.search(r"press\s+(space|enter|return)\b[^.]{0,30}?\b(start|begin|play)\b",
                  str(text), flags=re.I)
    return _STARTER_WORD[m.group(1).lower()] if m else None


_OCR_ENGINE = [None]


def _default_screen_reader(image) -> str:
    """Pixels -> words, lazy: only a caller that reads text pays for the engine. Any failure
    abstains with '' rather than guessing (Fig 10)."""
    try:
        if _OCR_ENGINE[0] is None:
            from sumoocr import SumoOCR
            _OCR_ENGINE[0] = SumoOCR()
        words = []
        for line in _OCR_ENGINE[0](image):
            text = str(getattr(line, "text", "") or "")
            if float(getattr(line, "conf", 0.0) or 0.0) >= _SCREEN_MIN_CONF and text.strip():
                words.append(text)
        return " ".join(words)
    except Exception:
        return ""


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


class GarcInterface:
    """PURE INTERFACE (WATSON 171): intent -> harness tool call, and nothing else.

    Stateless translation only: read a tool's own schema, fill its params, map a chosen
    key/click to the starter's exact protocol. No scores, no credits, no ranking, no choice --
    decision logic added here is a defect by construction (guarded by
    tests/test_garc_unified.py U5 and by the factory being the only notebook path). The one
    agent that decides is `tether.Agent` on `GARCWorld`, built by `garc_factory`."""

    @staticmethod
    def spec(tools, name):
        for t in tools or ():
            n = getattr(t, "name", None) or getattr(t, "tool", None)
            if n == name or (isinstance(t, dict) and t.get("name") == name):
                return t
        return None

    @staticmethod
    def params_for(tools, name, want, width, height):
        """Fill the tool's OWN schema, so a schema change is read rather than guessed."""
        spec = GarcInterface.spec(tools, name)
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

    @staticmethod
    def click_xy(gx, gy, width, height):
        """A coarse-grid cell -> a viewport coordinate (the legacy click enumeration)."""
        w, h = width or 1600, height or 1000
        return {"x": round((gx + 0.5) * (w - 1) / 5), "y": round((gy + 0.5) * (h - 1) / 4)}

    @staticmethod
    def sequence_params(key):
        """The starter's exact protocol for a key: a hold until the next turn."""
        return {"steps": [{"keys": [], "duration_ms": 50}, {"keys": [key], "duration_ms": 0}]}

    @staticmethod
    def translate(action, coord, tools, width, height):
        """One chosen intent -> (tool, params). `coord` is a viewport pixel position for a
        positioned ('click') action, as the core chose it from perception; a legacy
        '@click:gx,gy' action maps through the coarse grid. No choice is made here."""
        if action is None:
            return "wait", {"duration_ms": 50, "release_inputs": True}
        if action == "click":
            x, y = coord if coord is not None else (width // 2 or 320, height // 2 or 240)
            return "click", {"x": int(x), "y": int(y)}
        if isinstance(action, str) and action.startswith("@click:"):
            gx, gy = (int(v) for v in action.split(":", 1)[1].split(","))
            return "click", GarcInterface.click_xy(gx, gy, width, height)
        if GarcInterface.spec(tools, "sequence") is None \
                and GarcInterface.spec(tools, "press_key") is not None:
            return "press_key", GarcInterface.params_for(tools, "press_key", action, width, height)
        return "sequence", GarcInterface.sequence_params(action)


class PixelAgent:
    """LEGACY (WATSON 171): the pre-unification decision loop, kept only until the notebook
    path switches to the factory-built core agent. New decision logic belongs in
    `tether.Agent`/`garc_world.py`, never here; this class delegates all translation to
    `GarcInterface` above."""

    def __init__(self, cell: int = 16, screen_reader=None):
        self.cell = cell
        # the screen-read channel (WATSON 166): injected in tests, the lazy OCR engine live;
        # either way it returns words or abstains with '', never a meaning
        self._screen_reader = screen_reader or _default_screen_reader
        self.screen_text: str = ""
        self.screen_counter: dict = {}
        self.screen_starter = None
        self._starter_tries: int = 0
        self._screen_reads: int = 0
        self.aff: dict = defaultdict(lambda: {"tried": 0, "moved": 0, "refused": 0, "scored": 0})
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
        self.aff = defaultdict(lambda: {"tried": 0, "moved": 0, "refused": 0, "scored": 0})
        self.prev = self.last = None
        self.game += 1
        self.step_no = 0
        self.receipts = []
        self.idle = 0
        self.screen_text, self.screen_counter, self.screen_starter = "", {}, None
        self._starter_tries = 0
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
        return GarcInterface.spec(tools, name)

    def _params(self, tools, name, want, width, height):
        return GarcInterface.params_for(tools, name, want, width, height)

    def _read_screen(self, cur) -> None:
        """One screen reading: the game's own words and labelled counters (WATSON 166). Cadence
        is the caller's (every third step): OCR costs ~0.3 s a frame, and the starter text it
        looks for persists across frames. An unreadable screen changes nothing."""
        try:
            text = self._screen_reader(cur) or ""
        except Exception:
            text = ""
        self._screen_reads += 1
        self.screen_text = text
        counters = parse_counters(text)
        score = parse_counter(text)       # WATSON 169: labelled, else the bare in-play HUD
        if score is not None:
            counters["score"] = score
        elif not text.strip() and "score" in self.screen_counter:
            counters["score"] = self.screen_counter["score"]   # an abstention changes nothing
        self.screen_counter = counters
        starter = parse_starter(text)
        if starter != self.screen_starter:
            self._starter_tries = 0          # a new (or cleared) starter earns its own tries
        self.screen_starter = starter
        if starter is not None and starter not in self.keys:
            self.keys.append(starter)        # the screen named a control the brief did not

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
        # the screen's own words and counters (WATSON 166), read before the bet is closed so the
        # receipt carries the counter this frame shows; every third step, an abstention changes
        # nothing and the previous reading stands
        if _SCREEN_READ and cur is not None and self.step_no % 3 == 1:
            self._read_screen(cur)
        # BASELINE IS THE PREVIOUS INTERVAL, not this one. Computing it from (prev, cur) and then
        # crediting the effect of (last.before, cur) compares the SAME frame pair twice, so the
        # credit can never fire (WATSON 97: 73/73 receipts had moved == baseline).
        base = getattr(self, "_base", 0)
        if cur is not None and self.prev is not None:
            self._base = sum(r["n"] for r in regions(self.prev, cur, self.cell))
        # close the previous bet: credit the key that moved more than the interval BEFORE it
        scored_hit = False
        if self.last is not None and cur is not None:
            want = self.last["want"]
            moved, _same, rs = self._read_effect(self.last["before"], cur)
            row = self.aff[(self.game, want)]
            row["tried"] += 1
            hit = int(moved > base + 8)
            row["moved"] += hit
            # WATSON 169: beside pixel motion, a press under which the game's own counter
            # rose earns scored credit. Both readings must be present; a falling or absent
            # counter credits nothing, and the arm off omits the field entirely.
            dscore = None
            if _COUNTER_USE and _SCREEN_READ:
                prev_score = self.last.get("score")
                cur_score = self.screen_counter.get("score")
                if prev_score is not None and cur_score is not None:
                    dscore = cur_score - prev_score
                    if dscore > 0:
                        row["scored"] = row.get("scored", 0) + 1
                        scored_hit = True
            if _METHOD_CARRY:
                # compress the success to its kind: the position/object is thrown away, which is
                # what makes the result reapplicable on a board whose objects are different.
                m = self.methods[self._kind(want)]
                m["tried"] += 1
                m["moved"] += hit
                if _METHODS_PATH and self.step_no % 25 == 0:
                    self._save_methods()
            receipt = {"cycle": self.step_no - 1, "key": want, "moved": moved,
                       "baseline": base, "regions": len(rs),
                       "credited": bool(moved > base + 8),
                       "score": self.screen_counter.get("score"),
                       "health": self.screen_counter.get("health"),
                       "starter": self.screen_starter}
            if dscore is not None:
                receipt["dscore"] = dscore
            self.receipts.append(receipt)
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
            if scored_hit:      # a refused press earns no credit of either kind
                row['scored'] = max(0, row.get('scored', 0) - 1)

        # BET: untried controls first; then the ones with the best observed hit rate.
        untried = [k for k in self.keys if self.aff[(self.game, k)]["tried"] == 0]
        def rank(k):
            r = self.aff[(self.game, k)]
            local = (r["moved"] - r["refused"]) / max(1, r["tried"])
            # WATSON 169: the settled counter credit composes over the same row -- a key whose
            # presses raised the game's own counter ranks beside a key that moved pixels.
            # Arm off: this term is absent, byte-identical to the WATSON 166 ranking.
            if _COUNTER_USE:
                local += r.get("scored", 0) / max(1, r["tried"])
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
        # the screen's starter instruction, while it stands, is the pick (WATSON 166): the game
        # is telling any reader what begins it, and a phase where nothing has begun is not a
        # steering problem. Three tries, then set aside like any dead key (Fig 6).
        picked_starter = False
        want = None
        if _SCREEN_READ and self.screen_starter is not None and self._starter_tries < 3:
            starter = next((k for k in free
                            if _norm_key(k) == _norm_key(self.screen_starter)), None)
            if starter is not None:
                want, picked_starter = starter, True
                self._starter_tries += 1
        if want is None:
            want = (free_untried[0] if free_untried and (self.idle % 3 == 0 or not scored)
                    else (free[0] if free else "Space"))
        # a key that never earned anything after several trials is set aside, not deleted
        # (Fig 6): moved pixels, or -- with the counter arm on -- raised the counter
        def _paid(k):
            rr = self.aff[(self.game, k)]
            return rr["moved"] > 0 or (_COUNTER_USE and rr.get("scored", 0) > 0)

        if not picked_starter and self.aff[(self.game, want)]["tried"] >= 4 \
                and not _paid(want):
            self.idle += 1
            want = next((k for k in scored if _norm_key(k) not in held and _paid(k)), want)

        # The starter's exact protocol: a hold until the next turn for keys, or a click at the
        # viewport coordinate. `sequence` is the tether routine algebra on GARC's side.
        if want.startswith("@click:"):
            gx, gy = (int(v) for v in want.split(":", 1)[1].split(","))
            tool = "click"
            params = GarcInterface.click_xy(gx, gy, self.width, self.height)
        else:
            tool = "sequence"
            params = GarcInterface.sequence_params(want)
        self.last = {"want": want, "before": cur, "tool": tool,
                     "score": self.screen_counter.get("score")}
        return {"tool": tool, "params": params, "reason": {
            "residual": base, "key": want, "untried": len(untried), "game": self.game,
            "score": self.screen_counter.get("score"),
            "health": self.screen_counter.get("health"),
            "starter": self.screen_starter, "screen_reads": self._screen_reads}}
