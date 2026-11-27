WATSON 90 — after both gates, the routine slot is held by a long-budget actuator (2026-11-27)

GROUND (ground_pin_check3.log, cd82 90 cycles, both gates ON):
  routine_inert 18 · routine_cut 14 · routine_refused 5 · routine_unrealisable_at_mint 4 ·
  routine 1 · routine_rebid 14 · routine_end 0 · pin rows 0 · shelved routines 0 · kind-forms 0.
  Live routine at the end: `until(@actuator:o53/968) {TOUCH(o53)}`, `_routine_acts = 0`.
  Each rebid row says "the held routine re-bid at its checkpoint; a loss leaves its state as it was".

WHAT THIS MEANS: both gates worked -- the want-release death and the unrealisable-body death no
longer occur (the latter is now refused at mint with a named row). The transfer chain still does
not close, but the cause is now UPSTREAM OF BOTH GATES and outside the guard-defect fix: an
actuator routine with budget 968 occupies the routine slot and has produced zero actions. Its
guard `@actuator:o53` is a CONTINUE form that `_holds` returns False for by construction
(tether.py:23884: "its END, not a guard, says when it stops"), so it cannot terminate by its guard
inside this window.

STATUS: the requested fix (guard unreachability at mint and at run) is shipped and green. A
settled routine -> kind-form -> cross-game transfer is STILL NOT DEMONSTRATED. Do not read the
green gates as a capability result. The next question is a separate one: why an actuator routine
with a budget of hundreds and no act holds the slot, and whether its budget is derived or a cap
that was never set. That is a different mechanism and is NOT fixed here.

FIGURE CENSUS: Fig 5 (a guard that cannot end is an unverifiable plan) · Fig 6 (reach vs budget:
more search at the same reach) · Fig 9 (describe the effect before choosing a frame). Strained: none.
Anchor: ground_pin_check3.log; tether.py:23884-23885; 90 cycles, seed 1618, cd82 only.
