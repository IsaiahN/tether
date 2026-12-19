"""THE ONE GARC AGENT, BUILT BY A FACTORY (WATSON 171).

Separation ends here by construction: the only decision-maker on GARC is `tether.Agent`,
composed over the library exactly as the ARC path wires it (`arc_holdout.wire_agent`:
`Gamma(atoms, game=AGENT_GAME)` + `Config` + `Ledger` + `store.library_load`), acting on
`GARCWorld`. The gga adapter contributes ONLY its pure interface (`GarcInterface` +
`controls_keys`, loaded by path the way the notebook loads it): brief text -> the advertised
action surface, and a chosen intent -> one harness tool call. No ranking, no credit, no
starter rule, no counter logic lives in the adapter or in this factory's runner -- the runner
is plumbing for one fact about the harness:

  THE HARNESS IS ASYNC. A press's outcome frame arrives on the NEXT turn, while the core loop
  reads before/after inside one step. So each turn the runner (1) queues the arriving frame
  in the world, (2) closes the previous press with a given-action core step -- perceive bets
  on the presented (previous) frame, `env.step` presents the queued frame as its `after`,
  route/settle judge that pair -- and (3) chooses the next press on the now-presented frame
  and returns it through the interface. The aim a choose realised is snapshotted and handed
  back with the replayed press (`Agent.step(action, coord)`), because the core resets its
  aim per step. One core step per press, exactly as on ARC; nothing is double-counted.

A new game (the harness clock restarting, the same F3 boundary the legacy adapter used) or a
changed advertised action surface rebuilds the agent on a reset world -- the ARC wire builds
per game, and the library load is the carry, never a recording.
"""
from __future__ import annotations

import importlib.util
import time
from pathlib import Path

import gamma
import ledger
import store as door
import tether
from garc_world import GARCWorld

# arc_holdout.AGENT_GAME, duplicated as a literal: the factory must not import arc_holdout
# (it imports arcengine, which the GARC habitat does not ship). The scope string is the
# stream's constant, never a game's name.
AGENT_GAME = "stream"


def _load_interface(code_root=None):
    """The adapter module, by file path (the notebook's own loading trick): only its pure
    interface pieces are used -- `GarcInterface` and `controls_keys`."""
    root = Path(code_root) if code_root else Path(__file__).resolve().parent
    path = root / "kaggle" / "gga_adapter.py"
    spec = importlib.util.spec_from_file_location("gga_adapter_iface", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _default_screen_reader(rgb) -> str:
    """Pixels -> words through ocr_read's lazy engine. Abstains with '' on any failure."""
    try:
        import ocr_read
        return ocr_read.text_of(rgb)
    except Exception:
        return ""


class UnifiedGarcAgent:
    """The runner: harness turns in, interface tool calls out, one core agent between."""

    def __init__(self, interface_mod, *, cfg=None, library_dir=None, ledger_path=None,
                 actions=None, screen_reader="default"):
        self._mod = interface_mod
        self._cfg = cfg
        self._library_dir = library_dir
        self._ledger_path = ledger_path
        reader = _default_screen_reader if screen_reader == "default" else screen_reader
        self.world = GARCWorld(screen_reader=reader)
        self.agent = None
        self._pending = None          # (action, coord, by) chosen, not yet closed
        self._last_elapsed = None
        self.last_phases = {}         # WATSON 188: per-turn phase seconds (diagnostic only)
        self.turns = 0
        self.closed = 0
        if actions:
            self._build(list(actions))

    # -- construction (the ARC wire, minus arcengine) ------------------------------------
    def _build(self, actions) -> None:
        self.world.set_actions(actions)
        gam = gamma.Gamma(self.world.atoms(), game=AGENT_GAME)
        if self._library_dir and Path(self._library_dir).exists():
            door.library_load(gam, self._library_dir)
        led = ledger.Ledger(self._ledger_path) if self._ledger_path else None
        self.agent = tether.Agent(self.world, gam, self._cfg or tether.Config(), led)
        self._pending = None

    def _ensure_agent(self, actions) -> None:
        if self.agent is None:
            self._build(actions)
        elif list(actions) != self.world.actions():
            self.world.reset()
            self._build(actions)

    # -- one harness turn ------------------------------------------------------------------
    def turn(self, obs, tools=()) -> dict:
        info = getattr(obs, "info", None) or {}
        width = int(info.get("width", 0)) if isinstance(info, dict) else 0
        height = int(info.get("height", 0)) if isinstance(info, dict) else 0
        actions = []
        for k in self._mod.controls_keys(info):
            a = "click" if k == "@click" else k
            if a not in actions:
                actions.append(a)
        elapsed = float(getattr(obs, "elapsed_s", 0.0) or 0.0)
        if self._last_elapsed is not None and elapsed < self._last_elapsed:
            # a new game begins (clock restart): the pending press was never closed -- the
            # episode ended -- and perception/agent start cold, the library load is the carry
            self.world.reset()
            self.agent = None
            self._pending = None
        self._last_elapsed = elapsed
        self._ensure_agent(actions)

        _t0 = time.perf_counter()
        self.world.see_pending(obs)
        if self.world.board() is None:
            self.world.present_pending()
        _present = time.perf_counter() - _t0
        _t1 = time.perf_counter()
        if self._pending is not None:
            act, coord, _by = self._pending
            self._pending = None
            self.agent.step(act, coord)       # closes the press on its true before/after pair
            self.closed += 1
        _close = time.perf_counter() - _t1

        # Q2 phase B: the proper choose entry -- prepare_step runs the core's pre-choose
        # phases (turnover, alphabet, focal) on the presented frame, so choose() reads this
        # frame's state rather than the previous close's stale state.
        _t2 = time.perf_counter()
        if self.agent is not None:
            before, _focal, _prepared = self.agent.prepare_step()
        else:
            before, _prepared = {}, False
        _prepare = time.perf_counter() - _t2
        _t3 = time.perf_counter()
        if before and _prepared and self.agent is not None:
            chosen, by = self.agent.choose(before)
        else:
            chosen, by = (actions[0] if actions else None), "interface"
        aimed = getattr(self.agent, "_aimed", None) if self.agent is not None else None
        coord = tuple(aimed) if aimed is not None else None
        if chosen is not None:
            self._pending = (chosen, coord, by)
        tool, params = self._mod.GarcInterface.translate(chosen, coord, tools, width, height)
        self.last_phases = {"present": _present, "close": _close,
                            "prepare": _prepare, "choose": time.perf_counter() - _t3}
        self.turns += 1
        return {"tool": tool, "params": params,
                "reason": {"key": chosen, "by": by,
                           "coord": list(coord) if coord is not None else None,
                           "turn": self.turns, "closed": self.closed,
                           "score": before.get("screen.score")}}


def make_garc_agent(*, actions=None, brief=None, cfg=None, library_dir=None, ledger_path=None,
                    screen_reader="default", code_root=None) -> UnifiedGarcAgent:
    """Build the one GARC agent. `actions` (or the first turn's `brief`) name the advertised
    surface the interface read; the agent itself is the core library-composed loop."""
    mod = _load_interface(code_root)
    if actions is None and brief is not None:
        actions = ["click" if k == "@click" else k for k in mod.controls_keys(brief)]
    return UnifiedGarcAgent(mod, cfg=cfg, library_dir=library_dir, ledger_path=ledger_path,
                            actions=actions, screen_reader=screen_reader)
