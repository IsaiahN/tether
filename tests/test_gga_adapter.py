"""GARC adapter: the pixel-to-tool loop, with synthetic frames and no gga installed.

No game id, no title, no genre: the fixture gives a brief and pixels only, exactly as GARC does.
"""
import json
import os
import sys
import types

os.environ.setdefault("TETHER_AGENT_SEED", "0")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import importlib.util

import numpy as np

# Load by path: 'kaggle' is also Kaggle's SDK package name on this machine.
_spec = importlib.util.spec_from_file_location(
    'gga_adapter_local',
    os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                 'kaggle', 'gga_adapter.py'))
ga = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ga)


def obs(image=None, info=None, elapsed=10.0, held=None):
    o = types.SimpleNamespace()
    o.image = image
    o.info = info or {"controls": "ArrowLeft / ArrowRight to move, Space to jump",
                      "width": 640, "height": 480}
    o.frames = ()
    o.history = ()
    o.last_action = {}
    o.held = held or {}             # gga/gateway.py:93 -- a TOP-LEVEL field, not in last_action
    o.elapsed_s = elapsed
    return o


def screen(shift=0, block=False):
    a = np.zeros((64, 80, 3), dtype=np.uint8)
    a[20:40, 20:40] = (200, 30, 30)
    if shift:
        a[20:40, 20 + shift:40 + shift] = (200, 30, 30)
    if block:
        a[45:60, 50:70] = (20, 200, 20)
    return a


def test_controls_are_enumerated_not_guessed():
    brief = {"controls": "Use ArrowLeft and ArrowRight, Space jumps; click to fire"}
    keys = ga.controls_keys(brief)
    assert keys[:3] == ["ArrowLeft", "ArrowRight", "Space"], keys
    assert "@click" in keys


def test_regions_are_per_slot_not_averaged():
    rs = ga.regions(screen(), screen(shift=10, block=True), cell=8)
    assert len(rs) >= 2, "two separate changes must be two residuals"
    assert max(r["n"] for r in rs) > 0


def test_step_emits_a_declared_tool_and_credits_a_move():
    ag = ga.PixelAgent(cell=8)
    tools = []
    a = ag.step(obs(screen(), elapsed=12.0), tools)
    assert a["tool"] == "sequence" and a["params"]["steps"][1]["keys"], a
    first = a["params"]["steps"][1]["keys"][0]
    # the next frame changed where the first key was tried: a real effect, not an absence
    b = ag.step(obs(screen(shift=8), elapsed=12.2), tools)
    assert len(ag.receipts) == 1
    assert ag.receipts[0]["key"] == first
    assert b["tool"] in ("sequence", "click", "wait")


def test_new_game_clears_the_carry_but_not_the_method():
    ag = ga.PixelAgent(cell=8)
    ag.step(obs(screen()), ())
    g0 = ag.game
    ag.step(obs(screen(), elapsed=0.1), ())
    assert ag.game == g0 + 1
    assert all(v["tried"] == 0 for v in ag.aff.values())
    assert ag.keys  # the method (enumerated controls) survives; the occasion does not


def test_method_carries_across_games_but_not_the_object():
    """WATSON 119: a carried METHOD is a head start on a new board; the recording is dropped."""
    ag = ga.PixelAgent(cell=8)
    ag.step(obs(screen()), ())
    ag.step(obs(screen(shift=10)), ())          # first board: arrow kind credited
    assert any(m["moved"] for m in ag.methods.values()), "no method was compressed"
    o = obs(screen(), {"controls": "Use the arrow keys to steer.", "width": 80, "height": 64},
            elapsed=0.1)
    ag.step(o, ())                              # new game: elapsed reset marks the boundary
    assert ag.game == 2
    assert ga._METHOD_CARRY, "fixture: the carry arm must be on"
    # no object id or position may be in the carried method
    assert all(k in ("arrow", "activate", "letter", "@click") for k in ag.methods), (
        dict(ag.methods))
    was = ga._METHOD_CARRY
    ga._METHOD_CARRY = False
    try:
        off = ga.PixelAgent(cell=8)
        off.step(obs(screen()), ())
        off.step(obs(screen(shift=10)), ())
        assert not any(v["moved"] for v in off.methods.values()), "OFF arm changed behaviour"
    finally:
        ga._METHOD_CARRY = was


def test_real_briefs_yield_controls_not_prose():
    """WATSON 111: 'Fly home through' must not produce a Home key; 'arrow keys' must."""
    cases = {
        "Click Play to start. Use WASD or arrow keys to fly, move the mouse to aim.":
            {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "W", "A", "S", "D", "@click"},
        "Press any key to begin; use the arrow keys for one grid step per press.":
            {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"},
        "Use the arrow keys to steer. Press Space to start.":
            {"ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space"},
    }
    for brief, expected in cases.items():
        keys = set(ga.controls_keys({"controls": brief}))
        assert expected <= keys, (brief, expected - keys, keys)
        assert "Home" not in keys and "A" not in keys - {"A"}, (brief, keys)


def test_click_brief_enumerates_positions_not_one_center():
    """WATSON 108: 'Click Play' is a position, not screen centre."""
    ag = ga.PixelAgent(cell=8)
    o = obs(screen(), {"controls": "Click Play to start.",
                       "width": 1600, "height": 1000})
    ag.step(o, ())
    clicks = [k for k in ag.keys if k.startswith('@click:')]
    assert len(clicks) == 20, "the click affordance was not expanded into a grid"
    seen = []
    for _ in range(6):
        d = ag.step(obs(screen(), o.info), ())
        if d['tool'] == 'click':
            seen.append((d['params']['x'], d['params']['y']))
    assert len(set(seen)) > 1, "the agent clicked the same centre every time"
    assert all(0 <= x < 1600 and 0 <= y < 1000 for x, y in seen)


def test_refused_and_held_controls_are_read():
    """F2: refusals come in last_action; held keys come in the top-level `held` field."""
    ag = ga.PixelAgent(cell=8)
    ag.step(obs(screen()), ())
    key = ag.last['want']   # the action that the NEXT observation says was refused
    o = obs(screen(shift=4))
    o.last_action = {'ok': False, 'error': 'no-such-key',
                     'dropped': [{'tool': 'sequence', 'code': 'input_failed'}]}
    ag.step(o, ())
    assert ag.aff[(ag.game, key)]['refused'] == 1, "a refused action was not recorded"

    o2 = obs(screen(shift=8))
    o2.held = {'keys': ['ArrowRight']}         # protocol.py:125 / gateway.py:93
    ag.keys = ['ArrowLeft', 'ArrowRight', 'Space']
    ag.step(o2, ())
    assert ag.last['want'] != 'ArrowRight', "the agent stacked a key already held"


def test_held_letters_are_normalised_and_all_held_releases():
    """The harness lists 'a' where our brief enumerated 'A'; and all-held must restore contact."""
    ag = ga.PixelAgent(cell=8)
    ag.step(obs(screen()), ())
    ag.keys = ['A', 'W']
    o = obs(screen(), held={'keys': ['a']})
    d = ag.step(o, ())
    assert d['params']['steps'][1]['keys'][0] == 'W', "harness 'a' did not exclude our 'A'"

    o2 = obs(screen(), held={'keys': ['a', 'w']})
    d2 = ag.step(o2, ())
    assert d2['tool'] == 'wait' and d2['params']['release_inputs'] is True, (
        "all controls held: the agent stacked or gave up instead of releasing")


def test_new_game_uses_clock_reset_not_a_threshold():
    """F3: a half-second threshold wiped aff/receipts on every early step of the same game."""
    ag = ga.PixelAgent(cell=8)
    ag.step(obs(screen(), elapsed=0.1), ())
    g = ag.game
    ag.aff[(g, "ArrowLeft")]["tried"] = 7      # a book that must survive early steps
    ag.step(obs(screen(), elapsed=0.2), ())    # still the same game, still under 0.5 s
    assert ag.game == g, "an early step was mistaken for a new game"
    assert ag.aff[(g, "ArrowLeft")]["tried"] >= 7, "the book was wiped"
    ag.step(obs(screen(), elapsed=0.05), ())   # clock went backwards: a real context boundary
    assert ag.game == g + 1, "the new game was not detected"


def test_methods_persist_across_runs_kind_level_only():
    """WATSON 147: the membrane across runs carries kind rates, never a recording."""
    import tempfile
    p = os.path.join(tempfile.mkdtemp(), 'methods.json')
    was = ga._METHODS_PATH
    try:
        ga._METHODS_PATH = p
        ag = ga.PixelAgent(cell=8)
        ag.step(obs(screen(), elapsed=12.0), ())
        ag.step(obs(screen(shift=8), elapsed=12.2), ())   # a real effect, credited to a kind
        ag.new_game(obs(screen(), elapsed=0.1))           # boundary: the rates are saved
        assert os.path.exists(p), "the method summary was not written"
        with open(p, encoding='utf-8') as fh:
            saved = json.load(fh)
        assert saved and all(k in ('arrow', 'activate', 'letter', '@click') for k in saved), saved
        assert all(set(v) == {'tried', 'moved'} for v in saved.values()), saved
        ag2 = ga.PixelAgent(cell=8)
        assert {k: dict(v) for k, v in ag2.methods.items()} == {
            k: {'tried': v['tried'], 'moved': v['moved']} for k, v in saved.items()}
    finally:
        ga._METHODS_PATH = was


def test_credit_reaches_the_pick():
    """F1: a computed rank must be CONSUMED, not merely printed as `not scored`."""
    ag = ga.PixelAgent(cell=8)
    ag.step(obs(screen(), elapsed=12.0), ())          # first bet: ArrowLeft, in brief order
    # set up a clear preference: ArrowRight has paid twice as often as ArrowLeft
    ag.aff[(ag.game, "ArrowLeft")].update(tried=3, moved=1)
    ag.aff[(ag.game, "ArrowRight")].update(tried=3, moved=2)
    ag.idle = 1                                       # force the exploitation branch
    d = ag.step(obs(screen(), elapsed=12.2), ())
    assert d["params"]["steps"][1]["keys"][0] == "ArrowRight", (
        "the ranking was computed and discarded; the agent picked brief order")


def test_credit_compares_two_different_intervals():
    """WATSON 97: baseline and effect from the SAME frame pair can never credit an action."""
    ag = ga.PixelAgent(cell=8)
    ag.step(obs(screen(), elapsed=10.0), ())          # first frame: no bet to close
    ag.step(obs(screen(), elapsed=10.2), ())          # small motion, before the big one
    ag.step(obs(screen(shift=10), elapsed=10.4), ())  # big motion in the action's interval
    assert ag.receipts, "no receipt was written"
    last = ag.receipts[-1]
    assert last['baseline'] < last['moved'], (
        f"baseline and effect came from the same pair: {last}")
    assert last['credited'] is True, "a real effect was not credited"


def test_screen_counters_and_starter_are_parsed_from_words():
    """WATSON 165/166: the screen's own labelled counters and starter instruction, read as words.

    No game id and no meaning beyond the labels the screen itself prints. 'Highscore' must not
    be captured as 'score' (the announcer's number is not the player's counter)."""
    assert ga.parse_counters("Score: 12 Health: 3 Highscore: 99") == {"score": 12, "health": 3}
    assert ga.parse_counters("Move around with Arrow Keys") == {}
    assert ga.parse_starter("press space to start") == "Space"
    assert ga.parse_starter("Press Enter to begin") == "Enter"
    assert ga.parse_starter("Move around with Arrow Keys") is None


def test_screen_reading_is_consumed_by_the_pick():
    """WATSON 166: while the screen says press Space to start, that press is the pick -- and the
    counter rides the receipt. The reader is injected, so no OCR engine is needed here."""
    seen = []

    def reader(_img):
        seen.append(1)
        return "PRESS SPACE TO START Score: 7"

    ag = ga.PixelAgent(cell=8, screen_reader=reader)
    d = ag.step(obs(screen(), elapsed=12.0), ())
    assert d["params"]["steps"][1]["keys"][0] == "Space", (
        "the screen's starter instruction was read and discarded")
    ag.step(obs(screen(shift=8), elapsed=12.2), ())
    assert ag.receipts and ag.receipts[0].get("score") == 7, ag.receipts
    assert seen, "the screen reader never ran: the treatment did not execute"


def test_starter_press_is_set_aside_if_the_text_never_clears():
    """Fig 6: a key that never changes anything is set aside, not pressed forever."""
    ag = ga.PixelAgent(cell=8, screen_reader=lambda _i: "PRESS SPACE TO START")
    picks = []
    for i in range(6):
        d = ag.step(obs(screen(), elapsed=12.0 + 0.2 * i), ())
        picks.append(d["params"]["steps"][1]["keys"][0])
    assert picks[:3] == ["Space"] * 3, picks
    assert picks[3] != "Space", picks


def test_screen_read_off_arm_never_reads():
    """The arm off is byte-identical to the old behaviour: no reader call, brief order wins."""
    calls = []
    was = ga._SCREEN_READ
    ga._SCREEN_READ = False
    try:
        def reader(_img):
            calls.append(1)
            return "PRESS SPACE TO START"

        ag = ga.PixelAgent(cell=8, screen_reader=reader)
        d = ag.step(obs(screen(), elapsed=12.0), ())
        assert d["params"]["steps"][1]["keys"][0] == "ArrowLeft", d
        assert not calls, "the reader ran with the arm off"
    finally:
        ga._SCREEN_READ = was


def test_bare_hud_number_is_the_score():
    """WATSON 169: in play the screen shows a bare number, no label. The smallest plausible
    counter line is the player's score; a labelled counter always wins over a bare one."""
    assert ga.parse_counter("Score: 12", bare=34) == 12
    assert ga.parse_counter("Move around", bare=34) == 34
    assert ga.parse_counter("Move around", bare=None) is None


def test_counter_delta_is_credited_to_the_press():
    """WATSON 169: a rising counter credits the press that preceded the rise, per key."""
    ag = ga.PixelAgent(cell=8, screen_reader=lambda _i: "PRESS SPACE TO START")
    ag.step(obs(screen(), elapsed=12.0), ())            # Space (starter)
    ag.screen_counter = {"score": 0}
    ag.screen_starter = None
    scored = ag.step(obs(screen(), elapsed=12.2), ())   # closes Space, picks next
    want = scored["params"]["steps"][1]["keys"][0]
    ag.screen_counter = {"score": 7}                     # counter rose under `want`
    ag.screen_starter = None
    ag.step(obs(screen(), elapsed=12.4), ())             # closes `want`
    assert ag.aff[(ag.game, want)]["scored"] == 1, ag.aff[(ag.game, want)]
    assert ag.receipts[-1].get("dscore") == 7, ag.receipts[-1]


def test_ranking_consumes_the_counter():
    """WATSON 169: with starter text absent, the key whose presses raised the counter is picked."""
    ag = ga.PixelAgent(cell=8, screen_reader=lambda _i: "")
    ag.step(obs(screen(), elapsed=12.0), ())
    ag.aff[(ag.game, "ArrowLeft")].update(tried=3, moved=0, scored=3)
    ag.aff[(ag.game, "ArrowRight")].update(tried=3, moved=2, scored=0)
    ag.idle = 1
    d = ag.step(obs(screen(), elapsed=12.2), ())
    assert d["params"]["steps"][1]["keys"][0] == "ArrowLeft", (
        "the counter credit was recorded and discarded by the ranking")


def test_counter_arm_off_never_credits():
    """WATSON 169: the arm off is byte-identical -- no scored credit, no dscore on receipts."""
    was = ga._COUNTER_USE
    ga._COUNTER_USE = False
    try:
        ag = ga.PixelAgent(cell=8, screen_reader=lambda _i: "")
        ag.step(obs(screen(), elapsed=12.0), ())
        key = ag.last["want"]
        ag.screen_counter = {"score": 0}
        ag.step(obs(screen(), elapsed=12.2), ())
        ag.screen_counter = {"score": 9}
        ag.step(obs(screen(), elapsed=12.4), ())
        assert ag.aff[(ag.game, key)]["scored"] == 0
        assert "dscore" not in ag.receipts[-1], ag.receipts[-1]
    finally:
        ga._COUNTER_USE = was


def test_agent_is_deterministic():
    out = []
    for _ in range(2):
        ag = ga.PixelAgent(cell=8)
        out.append([ag.step(obs(screen(shift=s)), ()) for s in (0, 2, 4)])
    assert out[0] == out[1], "a non-deterministic agent changes score run to run"
