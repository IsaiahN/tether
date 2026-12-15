WATSON 160 — why the goal selector rarely fires: the series needs three readable cycles and the board offers one

USER: "the agent is brilliantly built but sloppily wired. you will need to help us correct this"
and earlier "lets fix it" (the bet -> press disconnect).

TRACE (ls20, 12 cycles, `runs/rdl_probe/loop4.jsonl`, at the write sites):
  - `goal_series 5`: series {'o16.rem_n': [0.0002]}, span [1, 4096], counts
    {'o16.rem_n': {'resolved': 1, 'satisfied': 0, 'scope': 1}}, `too_short ['o16.rem_n']`,
    `qualifies []`, `satisfied []`.
  - `goal_mint_first 4`: first ['o16.rem_n'], no_residual [] -- the goal slot DID have a residual.
  - `goal_choice 0`: selected None, all tallies 0.
  - `tether.py:23913-23915`: `if len(series) < MIN_REPEAT + 1: tally["too_short"] += 1; continue`.
  - `tether.py:23653-23661`: the series is HELD only for `operand-unreadable`; any other exit
    pops it, with the standing ruling in the comment: "unbound and slot-absent are HONEST -- a
    trend SHOULD die when there is nothing to trend".
  - So a goal candidate needs THREE consecutive readable cycles to be judged. On ls20 the one
    candidate was readable once.

THE HONEST SPLIT:
  - This is NOT obviously a defect. A trend that dies when its quantity disappears is correct.
  - It IS the measured reason `discriminate:goal` rarely acts, and therefore why the bet ->
    press wire has so few term-naming exits: the hypothesis needs a candidate that qualifies.
  - Fixing it by owing a too-short candidate across cycles would reverse a ruling: it would keep
    a series alive past the moment its quantity was readable, and it could resurrect a dead trend.
    That is a DECISION for the reviewer/Isaiah, not a seat patch.

OPTIONS (each needs its own ruling before code):
  a. Leave the rule. Accept that a one-cycle goal slot is never judged, and rely on other exits.
  b. Owe a too-short candidate: keep it queued (like the purse's owed form) until it has a
     reading or its slot is shown gone, recorded as owed, never as a verdict.
  c. Re-scope: judge a candidate on the readings available from the BET's own predictions (which
     exist every cycle) rather than the residual series alone -- the bet is 93% accurate and is
     the agent's actual model.
No code was changed by this record. Tree at the last L1 (`cba28cda` path + docs).
