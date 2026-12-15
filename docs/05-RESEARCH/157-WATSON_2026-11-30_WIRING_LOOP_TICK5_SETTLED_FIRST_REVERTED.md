WATSON 157 — wiring loop, tick 5: settled-first order REVERTED (the probe could not attribute it)

WIRE TRIED: `_settled_rank(entry)` -- 0 when `gamma.is_settled(entry)`, appended as the LAST field
of `_topk`'s order under an arm `TETHER_SETTLED_FIRST`. Derived from Fig 13 :69-71 (settled is
necessary to be composed over and not sufficient; usability is "a fact about how it composes")
and the fact that retrieval never read standing.

MUST-FAIL: `tests/test_settled_first.py` passed on the new code and the old code had no
`_settled_rank` (verified RED). Lint clean.

PROBE (same 12-cycle ls20, `conform/contact.py`):
  before this wire (loop3): 8 of 12 acted steps term-fed; exits draw 3, discriminate:goal 5,
                            system0 4
  after        (loop4): 3 of 12 term-fed; exits probe:3a 2, draw 1, system0 4, reflex 5
The count moved DOWN, and it moved without any evidence that the settled field had an OCCASION:
the exits themselves vary run to run (goal 5 in one, reflex 5 in another), so the number cannot
separate the wire from run variance. Committing on a decrease would be reading a number I did not
pre-register as attributable. REVERTED (`git checkout -- tether.py conform/arms.py`, test removed);
tree clean at `cba28cda`.

THE LESSON (for the next tick, recorded rather than repeated): the probe quantity must be
SPECIFIC to the wire. For an order field the right quantity is the field's own occasions -- how
often `is_settled` differs between entries that tie on every earlier field -- not the downstream
contact count, which confounds every other variation. That occasion count is deterministic and
would show in one run whether the wire can do anything at all (the panel precondition), before
any capability question.

CORRECTION CARRIED FROM THIS TICK: WATSON 154 cited `gamma.py:574` ("Orders retrieval only;
settled is untouched") as evidence that retrieval ignores settledness. Read at its site, that
line is about the CARRY_W mix not mutating settled status -- a different quantity. The claim that
retrieval never reads standing was not established by it, which is why this tick's wire had to be
tried and measured rather than assumed.
