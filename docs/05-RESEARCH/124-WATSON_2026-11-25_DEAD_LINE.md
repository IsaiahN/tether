WATSON 124 — a dead line is a verdict with kind and scope, not more trials

RESIDUAL (effect terms): the agent keeps pressing a control that has never moved the board; a human
test-taker stuck on one question for 50 of 60 minutes sets it aside and goes to the next.

DERIVATION (figures, verbatim):
  - Fig 5 :847 "a term whose residual PERSISTS AND DOES NOT TREND DOWN is the one to point the
    refusal at, which is the same shrinking test the selector already runs." -> use the same test.
  - Fig 2 :260 "Provenance shows a ruling was reached legitimately. It never shows it was right:
    the ground does that" -> the refusal names the evidence, it is not a mood.
  - Fig 9 :1020 "are not one hard question but several well-formed ones. Split it rather than
    search." -> a dead line is one scope, not the whole board; try a different KIND of affordance.
  - Fig 13 "Unreachable is a verdict here, not a silence" -> record the closure searched.
  Verdict: TRIANGULATED (Fig 5 + Fig 9 + Fig 13).

WORLD: the user's test-taking witness (drop the question hanging for 50 of 60 minutes) is the same
shape as Fig 5's shrinking test; it corroborates, not decides.

FIX (L1): a per-game, per-KIND residual series. When a kind's residual persists and does not trend
down across a window, record a `line_dead` receipt naming kind, trials and scanned closure, exclude
that kind from the next pick, and try a different kind; if all kinds are dead, `skip` rather than
burn the budget on a line already declared dead. Arm `TETHER_GARC_DEAD_LINE` (default ON), OFF
byte-identical, must-fail test with static frames.
