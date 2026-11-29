WATSON 108 — why two sample games can never start under the current adapter

SOURCE (games.json, fetched as a single file from competition data, read this tick):
  asteroid_capitalist controls: "Click Play to start. Use WASD or arrow keys to fly, move the
  mouse to aim, and hold the left mouse button to fire continuously ..."
  cavebots controls: "Click PLAY. Left-click a block next to open ground to dig it ..."
  blarglike controls: "Press any key to begin; use the arrow keys for one grid step per press ..."
  off_line controls: "Press Space to start, and again after dying; use the arrow keys to steer."

CURRENT ADAPTER: `controls_keys` returns '@click' when the brief mentions click, and `step` emits a
single `click` at `(width//2, height//2)` every time. It also looks for literal `ArrowLeft` etc. and
single-letter `wasd` tokens -- "arrow keys" and "WASD" in these briefs match neither. So:
  - asteroid_capitalist and cavebots: the only affordance is a center click, which is not where
    PLAY is; the game never starts, so its best reading stays at the idle floor.
  - blarglike and off_line: no parsed key, so the fallback keys are pressed and the game starts.
Two of the four public games are structurally unstartable. Averaged with the other two, that is
exactly the shape of a ~0.007 score.

DERIVATION: Fig 11 "capability is a property of agent-and-habitat; an improvement that does not
change contact changes nothing" -> a click that never reaches PLAY has no contact. Fig 1 "residual
indexed by object slot" -> enumerate candidate click positions instead of collapsing them to one
center point. Fig 9 "describe the residual before you go looking" -> the brief itself names the
missing affordance; no game identity is read.

FIX (L1): expand '@click' into a coarse grid of viewport positions (untried first), key each
position separately in the affordance table, and emit `click` at that pixel. No answer encoding:
the grid is the agent's own search, and the next frame decides which click paid.

FIGURE CENSUS: Fig 11, Fig 1, Fig 9. Strained: none.
