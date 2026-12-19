"""WATSON 171: ONE agent on GARC -- the core tether.Agent, library-composed, on GARCWorld.

The gga adapter is an interface only (frame decode, brief controls, tool params); every
decision is the core agent's. The harness is async (the after-frame arrives next turn), so the
factory's runner closes each press with a given-action step when the next frame arrives.

  U1  the factory builds a tether.Agent on a GARCWorld (never a PixelAgent)
  U2  turn 0 presents the first frame and returns a declared key action as a tool call
  U3  turn 1 closes the previous press through env.step with the correct before/after pair
  U4  the screen counter migrates into GARCWorld as the screen.score slot
  U5  no decision logic lives in the factory/world sources (the guard the user asked for)
Must fail before the change: garc_factory does not exist and GARCWorld has no presentation
queue or screen slot.
    python tests/test_garc_unified.py
"""
from __future__ import annotations

import os
import sys
import types

os.environ.setdefault("TETHER_AGENT_SEED", "0")
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np  # noqa: E402

import garc_factory  # noqa: E402
import garc_world  # noqa: E402
import tether  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACTIONS = ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown", "Space"]


def screen(shift=0):
    a = np.zeros((64, 96, 3), dtype=np.uint8)
    a[10:22, 10 + shift:22 + shift] = (200, 30, 30)
    a[10:22, 50:62] = (30, 30, 200)
    return a


def obs(img, elapsed=1.0):
    info = {"controls": "Arrow keys and Space", "width": 96, "height": 64}
    return types.SimpleNamespace(image=img, frames=(), info=info,
                                 elapsed_s=elapsed, held={}, last_action={})


def main() -> int:
    scores = iter(["Score: 0", "Score: 1", "Score: 2", "Score: 3", "Score: 4"])
    runner = garc_factory.make_garc_agent(actions=ACTIONS,
                                          screen_reader=lambda _rgb: next(scores, "Score: 9"))
    assert isinstance(runner.agent, tether.Agent), type(runner.agent)          # U1
    assert isinstance(runner.world, garc_world.GARCWorld)

    a0 = runner.turn(obs(screen()))                                            # U2
    assert a0["tool"] in ("sequence", "press_key"), a0
    key0 = a0["params"]["steps"][1]["keys"][0] if a0["tool"] == "sequence" \
        else a0["params"].get("key")
    assert key0 in ACTIONS, a0

    runner.turn(obs(screen(shift=4), elapsed=1.2))                             # U3
    assert runner.world.sent and runner.world.sent[0][0] == key0, runner.world.sent
    assert runner.agent.cycle >= 1, runner.agent.cycle

    # U6: harness frames are JPEG BYTES, not ndarrays (the closed-loop pilot's bug: decode
    # returned None for bytes, nothing presented, the runner fell back to actions[0] forever)
    import io as _io

    from PIL import Image as _Image
    buf = _io.BytesIO()
    _Image.fromarray(screen(shift=8)).save(buf, format="JPEG")
    jpeg_obs = types.SimpleNamespace(image=buf.getvalue(), frames=(), info=obs(screen()).info,
                                     elapsed_s=1.4, held={}, last_action={})
    direct = garc_world.GARCWorld()
    assert direct.see(jpeg_obs), "a JPEG-bytes frame presented nothing"        # U6 direct
    runner.turn(jpeg_obs)
    runner.turn(obs(screen(shift=12), elapsed=1.6))
    seen = runner.world.observe()
    assert seen, "nothing presented after a JPEG-bytes frame"                  # U6
    assert "screen.score" in seen, sorted(seen)                                # U4

    # U7: a noisy gradient JPEG frame must present a BOUNDED slot count (the 645k-slot,
    # 46,000 s close measured on a real frame -- perception coarsening is Q2's first piece)
    import io as _io2

    from PIL import Image as _Image2
    rng = np.random.default_rng(0)
    grad = np.tile(np.arange(96, dtype=np.uint8) * 2, (64, 1))
    noisy = np.stack([grad, grad // 2, np.full_like(grad, 180)], axis=-1)
    noisy = np.clip(noisy.astype(int) + rng.integers(-25, 26, noisy.shape), 0, 255).astype(np.uint8)
    noisy[10:22, 10:22] = (200, 30, 30)
    buf2 = _io2.BytesIO()
    _Image2.fromarray(noisy).save(buf2, format="JPEG", quality=55)
    noisy_obs = types.SimpleNamespace(image=buf2.getvalue(), frames=(), info=obs(screen()).info,
                                      elapsed_s=3.0, held={}, last_action={})
    bounded = garc_world.GARCWorld().see(noisy_obs)
    assert 0 < len(bounded) < 5000, f"slot explosion: {len(bounded)} slots"     # U7

    # U8: the starter instruction the screen prints publishes as screen.starter (index+1
    # over the advertised actions; Space is index 4 in ACTIONS, so 5)
    starter_world = garc_world.GARCWorld(
        screen_reader=lambda _rgb: "PRESS SPACE TO START Score: 3")
    starter_world.set_actions(ACTIONS)
    seen_starter = starter_world.see(obs(screen()))
    assert seen_starter.get("screen.starter") == 5, seen_starter.get("screen.starter")  # U8

    # U9: prepare_step is the proper choose entry -- it runs the pre-choose phases on the
    # presented frame (slots registered, before observed) so a following choose() sees this
    # frame's turnover, not the previous frame's stale state (Q2 phase B)
    r2 = garc_factory.make_garc_agent(actions=ACTIONS, screen_reader=lambda _rgb: "")
    r2.world.see(obs(screen()))
    before2, _focal2, ok2 = r2.agent.prepare_step()
    assert ok2 and before2 and r2.agent.slots, (ok2, r2.agent.slots[:4])          # U9

    # U12: the runner records per-phase seconds each turn (WATSON 188 cost-split
    # profile; diagnostic only -- nothing in the agent reads last_phases)
    r4 = garc_factory.make_garc_agent(actions=ACTIONS, screen_reader=lambda _rgb: "")
    r4.turn(obs(screen()))
    r4.turn(obs(screen(shift=4), elapsed=1.2))
    phases = r4.last_phases
    assert set(phases) == {"present", "close", "prepare", "choose"}, phases      # U12
    assert all(isinstance(v, float) and v >= 0 for v in phases.values()), phases  # U12

    for rel in ("garc_factory.py", "garc_world.py"):                           # U5
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            text = fh.read()
        assert "PixelAgent" not in text, rel
        assert "def rank" not in text, rel

    print(f"unified ok: first={key0} cycle={runner.agent.cycle} sent={runner.world.sent} "
          f"screen.score={seen.get('screen.score')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
