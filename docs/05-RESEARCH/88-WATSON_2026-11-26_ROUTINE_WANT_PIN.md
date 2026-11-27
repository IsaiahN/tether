WATSON 88 — the guard's reach fell BETWEEN mint and run; hold the want (2026-11-26)

RESIDUAL (effect terms): a routine adopts on a readable guard, runs five cycles later, and ends
`routine_end: blocked / never_bound`; nothing shelves, nothing crosses games. WATSON 87 located
the death; this WATSON locates why the mint gate did not prevent it.

DOMAIN CENSUS (before any figure line chosen):
  R: arity 1 (one guard, two readers) · symmetry broken (mint vs execution time) · scale 5 cycles.
  - mint domain: actors = candidate/guard/CAN; currency = bits paid; anchor = the ledger's
    `routine` row. CAN at c25 = yes.
  - execution domain: actors = routine/guard/objective; currency = readability; anchor = the
    ledger's `guard_unreadable` row. goal_residual at c30 = None, exit unbound.
  - union: one guard read twice at two times = a DEBT, its own loop; not two independent slots.
  - order (Fig 3): mint upstream of run; the run's answer must feed the mint's gate.

DERIVATION (before the conclusion):
  - Fig 1: "guards: support · reach · novel" / "support evaluated per slot" -> the plan's
    support is a property of the slot at the time it is relied on, not a one-time fact at mint.
  - Fig 5: "the three guards, all of which must pass" / "Any one of them at zero stops the mint
    entirely." -> a guard whose objective can vanish before execution is at zero support.
  - Fig 6 (AMENDMENT): "What is recorded only grows. What is reachable is derived, and it can
    fall." -> reach CAN fall after a successful mint, from a release rather than a deletion;
    a plan priced on that reach must carry the debt.
  - Fig 9: "Disagreements that do not shrink with effort, where each rule keeps working well on a
    different subset, are not one hard question but several well-formed ones. Split it rather
    than search." -> the disagreement is not CAN-versus-residual as two readers to tune; it is
    one guard at two times. The split is temporal, and the fix is at the boundary.
  - Fig 13: "Unreachable is a verdict here, not a silence" -> the ending must still say BLOCKED,
    never be collapsed into DONE (routine.py's own standing rule). The fix therefore cannot be
    to make the guard read true when it is unreadable.

MEASUREMENT THAT CHANGED THE DESIGN (diag_guard_gate.py, read-only wrappers):
  c25: can(o48.col)=yes with bound=null, want=`above . all<o49.col>`, gap=8;
       goal_residual(o48.col)=0.127 (readable) with gap 8 / span 63.
  c29: goal_hypothesis_end(o48.col, ended_by=untested) -> `_hyp_end` -> `_release_link` pops the want.
  c30: goal_residual(o48.col)=None, exit=unbound, bound=null; routine_end outcome=blocked.
  So a mint-time readability gate would NOT have prevented this death: the guard was readable
  at mint. That premise was killed by measurement before any code was written.

CONCLUSION / RULING (settle-only, as Isaiah ruled): hold the wants a plan's guards read, for the
life of the live routine. `_pin_routine_wants` records (id(self.routine), {guard: want}) at
adoption (tether.py:26103+); `_release_link` skips a pinned slot/name while that routine is live
(tether.py:12603+). Keying on the routine's identity means a new routine inherits nothing and no
clearing site is owed. The routine still ends BLOCKED honestly if it truly cannot read the guard.
Arm `TETHER_ROUTINE_WANT_PIN`, default ON; OFF is byte-identical behaviour.

ANCHOR: AB_CARRY/led_A.jsonl c25/c29/c30; diag_guard_gate.log; tether.py:26103, 12603-12617;
tests/test_m2.py::check_routine_want_survives_goal_end (constructs the defect, checks both arms).

FIGURE CENSUS: Fig 1 (support per slot) · Fig 5 (three guards, product not checklist) · Fig 6
(reach falls though record grows) · Fig 9 (split, describe in effect terms) · Fig 13 (unreachable
is a verdict) · Fig 3 (upstream first). Strained: none.
