WATSON 87 — why chunked routine transfer never worked: the treatment never existed (2026-11-26)

GROUND (corrected A/B on the exact feeder.watch construction, ab_routine_carry2.py):

  A (cd82, 90 cycles): routine=1, routine_end=1, settled terms=15, ag.routines=0,
                       routines_by_kind()=0 kind-forms.
  B_off (ar25, 90):    routine=3, routine_end=3, routine_bound=0, levels=0
  B_on  (ar25, 90):    routine=3, routine_end=3, routine_bound=0, levels=0
  OFF and ON are byte-identical because A produced NOTHING to carry. The third A/B in a row
  failed for a different reason; each failure located one link, which is the method working.

THE BREAK, FROM THE LEDGER (AB_CARRY/led_A.jsonl):

  cycle 25  routine       adopted: chunked=false, considered=6, cost=9.0
  cycle 30  routine_end   {"blocked_why":"never_bound","outcome":"blocked",
                           "routine":"expect(o48.col) {until(o48.col/8) {BECOME(o48.col,+)}}"}
  cycle 30  guard_unreadable {"exit":"never_bound"}  (exactly one such row in the whole run)

  tether.py:23903-23904 assigns never_bound when the guard's slot IS still present on the board
  but nothing was ever bound to it -- a SUPPLY failure, distinct from subject_departed. The routine
  therefore ends BLOCKED, not DONE. tether.py:14517-14519 shelves only on why==Rt.DONE and acts>0,
  so it is correctly NOT shelved. self.routines stays empty; routines_by_kind() has no rows;
  _carry_routines_in carries zero; _carried_cands has nothing to bind; B_off == B_on.

VERDICT: the chunking sweep's thin null was NOT a test of routine transfer. Its carried treatment
(kind-formed routines from game A) never existed, so the null is uninterpretable -- this is the
corpus's named PANEL PRECONDITION failure ("the treatment did not exist") at the mechanism level.
The agent's transfer machinery is fine; it was never given a settled routine to transfer.

WHAT IS ACTUALLY STUCK: upstream, at guard binding. The routine that formed chose a guard
(o48.col) that can never be bound on that board. Fig 5: it is an UNREACHABLE plan, priced and
adopted anyway. A routine whose guard is readable would DONE-settle, enter the shelf, become a
kind-form, and reach the transfer path. The fix belongs at routine formation/reach, not at the
carry path, which is already complete (WATSON 86).

STOP RULE for the next build: before treating a null in this chain as a finding about transfer,
read the A-ledger's routine_end outcome. If it says blocked, the treatment did not exist.

FIGURE CENSUS: Fig 5 (settled before composable; reach), Fig 4 (methods cross), Fig 9 (describe
the residual before choosing a frame), Operators/guard. Strained: none.
Anchor: AB_CARRY/led_A.jsonl c25/c30; tether.py:14517-14519, 23901-23904; WATSON 86.
