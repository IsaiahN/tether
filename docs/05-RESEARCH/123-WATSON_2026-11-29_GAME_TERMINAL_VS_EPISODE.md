WATSON 123 — a game ending is not the episode ending

QUESTION: can a game quit sooner on its own, so the scored run ends early?

SOURCE (read from the competition data):
  - `gga/state.py:23` the reader's STATES include `terminal` (the game's own death/win state);
    line 98 `playing = state in {"playing", "terminal"}`. So a game reaching its terminal state is
    still counted as PLAYING by the harness -- it may return to a menu and restart (blarglike's
    brief: "press R to play again"; off_line's: "Press Space to start, and again after dying").
  - `gga/game.py:763-765` `is_terminal()` is `_stopped or _driver_done or (budget elapsed)`. The
    game's own terminal state is NOT one of them. `gga/browser.py:413-417` raises EpisodeEnded only
    on the wall-time cap or the frame/budget limit.
  - `gga/gateway.py:13` POST /stop "end the episode" is a GATEWAY endpoint. The trusted gateway owns
    it; the agent's tools (`click/move/drag/scroll/press_key/hold_keys/key_down/key_up/wait/sequence/
    skip`) include no quit.
  - `gga/game.py:643` get_score keeps "the run's best validated reading ... a menu/setup/loading
    poll does not erase it", so a game that dies early keeps its best score but the harness still
    plays the remaining budget.

DERIVATION (figures):
  - Fig 10 :198 "The seat that keeps the ground reachable, and what it may never author." The
    episode clock belongs to the gateway; calling /stop from our side would author the ground.
  - Fig 2 :185 "Whatever settles the question and does not change its answer because of what any
    frame thinks" -- an episode length the agent chooses is not an anchor.
  - Fig 11 :358 "A test harness is a substituted habitat. Which is why a synthetic solve proves
    wiring and never capability." A shortened episode is a different habitat.
  Verdict: TRIANGULATED (Fig 10 + Fig 2 + Fig 11).

VERDICT: The game CAN reach its own terminal state (death/win), but that does not end the scored
episode -- the harness keeps playing to its 10-minute budget and keeps the best reading. The agent
has no quit tool; only the trusted gateway can /stop, and using it from our side would be tampering
with the ground. So neither a game's own end nor an agent "quit" shortens the ~5h scoring run.

What would change this: a host-provided shorter-hours competition or published per-game partial
scores, neither of which exists in the shipped protocol.
