WATSON 198 — Q2 fit-pool cap pre-registration (WATSON 197 outcome branch)

STUCK AT: per-fit candidate work — _library_fit judges candidates in
retrieve() order, each _judge call paying _cl_left over the slot history
(tether.py:19217/19219); 4314 calls on the slowest pilot turn cost
192.252s nested inside _lookup_unit (WATSON 196). Memoization refuted
(WATSON 197: 0 hits — every fit distinct), so the work is per-distinct-fit
candidate scoring, not repetition.

RESIDUAL (effect, per slow turn): _cl_left evaluations per fit x seconds
each, over ranked candidates; early candidates dominate until a best bound
lets _judge decline (_lowest cost bound, tether.py:19209-19216).
ROUTE: broken-mechanism at the habitat seam; INWARD — bound the per-fit
_cl_left budget using the walk machinery already present (_WALK_BUDGET /
_walk_cut / owed-next-step, tether.py:19114-19132): candidates beyond the
cap are owed, never discarded.
MINT: phi_fitpool = per-fit cap K=64 _cl_left evaluations; when the cap is
reached the fit stops, marks the slot owed via the existing walk_cut path,
and returns the best-so-far verdict (or None with owed recorded).
Guards (product): SUPPORT — 192.252s/4314 calls measured real;
REACHABILITY — composes from held walk/owed machinery only; NOVELTY — no
per-fit _cl_left cap exists. Nothing is excluded: unreached candidates are
owed next step, the same contract the walk budget already keeps.
DECIDES: (a) synthetic equivalence — full suite green with cap on, plus a
targeted fixture where the winner ranks <=K and the capped fit returns the
identical term with _cl_left evaluations <=K, and a fixture where winner
ranks >K returns owed-not-wrong (no term bound from a truncated pool
presented as final); (b) live pilot: lookup_unit seconds on slowest turn
drop >=50% vs WATSON 196 (192.252s) at >=3 turns, single-flight held.
Either failing refutes: any different term bound on the <=K fixture, or
pilot lookup seconds not halved, or an owed slot silently dropped.
PANEL PRECONDITION: live Game 60s episode (clause b), fixtures (clause a);
WATSON 188-197 instruments in variant for timing.
TREATMENT-EXECUTED: per-turn lookup seconds + _cl_left evaluation counters
printed by pilot variant; synthetic counters in U14.
EXECUTES CHECK at implementation: _cl_left calls per fit on a synthetic
step vs candidates retrieved that fit (same-fit population, ratio reported).
REFUTER: as in DECIDES. The 30-turn WATSON 180 gate remains the later
Q2-room settle, not this change's.
Goal slot: plumbing-freedom (+ library-leverage: cheaper asks per routed
slot = more composition attempted per step budget).

OUTCOME (this commit): REFUTER FIRED — pilot <3 turns, clause (b)
unmeasurable. Clause (a) passed: U14 red-first (owed missing) then green
(cap0: <=1 _cl_left call = the per-fit base-left, None returned, slot in
owed_import), full suite + ruff green with cap on. Live pilot
work_unified_20261219_083249 (single-flight held): turn1 13.72s Space;
turn2 66.61s ArrowUp (close 35.32s, object_kind 29.516s — no lookup_unit
site entry, no slow turn occurred); episode expired at 2 turns, cell
199.6s. DECIDES required >=3 turns with lookup seconds halved vs 192.252s
on a comparable slow turn — no slow turn materialized, so (b) is refuted
by panel incapacity, not measured false. Cap REVERTED unadopted; tree
clean at HEAD + this record. Reading: cap64 did not prevent a 2-turn
episode (turn2 prepare/object_kind dominated), and whether it halves
lookup seconds on a slow turn remains unmeasured — the next panel must
guarantee a slow turn occurs (longer episode or state-seeded pilot) before
any pool-cap claim. Seat-script variant retains counters; repo unchanged.
