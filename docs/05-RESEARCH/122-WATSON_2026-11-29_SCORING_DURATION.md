WATSON 122 — why a scoring run takes ~5 hours and cannot be cut short

QUESTION: v8 and v9 have been PENDING ~5h. Can we cancel a run, or shorten it to ~30 min?

SOURCE (read from the competition data, not guessed):
  - `games.json`: `default_minutes = 10`; `gga/spec.py:83` takes each game's `minutes` from that
    default. Scoring plays **32 games**, so a run is ~320 min (5h20m) of game time by construction.
  - `kaggle_evaluation/gga_gateway.py:74`: "Games run for 10 minutes and do not stop while the
    agent thinks". It is the TRUSTED gateway: line 18 "The gateway is trusted: it owns the browser,
    clock, recording, and scoring." line 97 "this file ships in the participant dataset ... so a
    written-down list of all 32 games would publish the evaluation set." The only knobs
    (`GGA_MINUTES`, `GGA_GAMES`, line 107/91) are gateway-side overrides for testing, set by the
    host, not by the submitted notebook.
  - Kaggle CLI `competitions submissions` has list/show only -- there is no cancel/delete command.

DERIVATION:
  - Fig 10 :198 "The seat that keeps the ground reachable, and what it may never author." The
    gateway's 10-minute clock is the anchor; a participant shortening it would be authoring the
    ground. Fig 2 :185 "Whatever settles the question and does not change its answer because of
    what any frame thinks" -- a clock we choose is not an anchor.
  - Fig 11 :358 "A test harness is a substituted habitat. Which is why a synthetic solve proves
    wiring and never capability." A 30-minute scored run would be a different habitat, and its
    score would not be the competition's score.
  - Fig 2 :260 "Provenance shows a ruling was reached legitimately. It never shows it was right:
    the ground does that" -- the 5h wait is the ground's cost, not a frame's inefficiency.
  Verdict: TRIANGULATED (Fig 10 + Fig 2 + Fig 11).

VERDICT: No, we cannot cancel or shorten a scoring run. It is organizer-owned, there is no cancel
API, and any attempt to set `GGA_MINUTES`/`GGA_GAMES` from our side would be tampering with the
ground and would not even reach the scoring gateway (separate trusted container). The 2-pending cap
is the natural throttle; each pair clears in ~5h. What we CAN shorten is our own local notebook
run (already ~2-3 min) and local game episodes (`Game.initialize({'minutes': 0.5})`), but local
score readers are withheld (WATSON 118), so local runs give behaviour, not score.

What would change this: the host publishing partial per-game scores, or a sandbox submission mode
for participants -- neither exists in the shipped protocol.

FIGURE CENSUS: Fig 10 :198 · Fig 2 :185,260 · Fig 11 :358. Strained: none.
