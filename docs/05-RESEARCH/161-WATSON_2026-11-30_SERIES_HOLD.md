WATSON 161 — the series persists through non-observation; the trend test can finally run (COMMITTED)

DERIVATION: a residual series is the trend the selector reads (Fig 5 :847-848). It was popped at
any non-verdict exit, under the ruling "a trend SHOULD die when there is nothing to trend". That
ruling is right, and it left open what NOTHING means. The tracker's own law answers it one level
up (`arc_percept.Objects`): "An object not found is NOT dead -- it persists through non-observation,
and dies only when its cells are taken over". So a slot the habitat still lists persists; a slot it
no longer lists is popped. `operand-unreadable` keeps its existing hold.

FIX (L1, `TETHER_SERIES_HOLD` default ON; OFF byte-identical): `_series_keep(slot, why)` -- keep on
`operand-unreadable`, else keep while `slot in env.slots()`. The pop path is otherwise unchanged.

MUST-FAIL (`tests/test_series_hold.py`): H1 listed slot kept; H2 unlisted slot popped; H3
operand-unreadable kept; H4 OFF arm pops. Verified RED on the previous code (`_series_keep` absent).
Ruff clean.

PROBE (ls20, 12 cycles, goal_series rows):
  before (loop4): series {'o16.rem_n': [0.0002]} every cycle, `too_short ['o16.rem_n']`
  after  (loop5): cycle 6 [0.0002, 0.0002]; cycle 7-11 [0.0002, 0.0002, 0.0002]; `too_short []`
                  from cycle 7; a new candidate (o11.add_n) enters short at cycle 11
The pre-registered count moved: a candidate now reaches the length the shrinking test needs.

AND THE HONEST SEQUEL: `qualifies []` -- the series is FLAT, not shrinking. Before this wire the
selector could not tell flat from unmeasured; now it reads flat, which is a real verdict. Fig 5's
amendment then points somewhere else: a residual that persists and does not trend down is the one
to point a REFUSAL at, not a goal. That is a separate question and is not stacked here.

No price or threshold was edited. No submission. The game minted 1 and settled 4 this run.
