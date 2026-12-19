WATSON 201 — Q2 slow-turn-guaranteed panel pre-registration (fit-pool retry, panel repaired)

STUCK AT: the panel, not the mechanism — three WATSON 200 attempts expired
at 2 turns (max close 35.63s) because turn-1/2 prepare+object_kind consume
the 60s game clock before a slow routed turn can occur. Lookup-halving is
unmeasured, not false (WATSON 200 outcome).

RESIDUAL (effect, per slow turn): lookup_unit seconds on a >60s close turn
(baseline 192.252s, WATSON 196) under the K=64 fit-pool cap (WATSON 198/200
design, reverted unadopted twice on panel grounds only).
ROUTE: broken-mechanism at the habitat seam; INWARD — repair the panel:
NB_TRAIN_S=300 live pilot (5-minute game episode) so turns accumulate to
the many-slot state where slow closes occur, single-flight vs contact runs.
MINT: phi_fitpool3 = identical cap implementation as WATSON 198 (counter in
_judge, break at 64 _cl_left evals, fit_pool_cut owed row, nothing dropped).
Guards (product): SUPPORT — 192.252s slow-turn lookup measured; REACHABILITY
— held walk/owed machinery; NOVELTY — cap not in HEAD.
DECIDES: (a) synthetic equivalence as WATSON 198/200 (suite green; U14
cap0 owed-not-dropped; <=K winner identical); (b) on the guaranteed panel:
first pilot must produce a >60s close turn (else panel-incapable banked,
one retry with NB_TRAIN_S=600 permitted, then stop); on that turn
lookup_unit seconds <=96.1s (halved vs 192.252s) with fit_pool_cut rows
present in ledger. Refuter: any different term on <=K fixtures, owed slot
dropped, no >60s turn in either episode length, or lookup seconds not halved.
PANEL PRECONDITION: NB_TRAIN_S=300 live Game (slow-turn guarantee attempts
above), single-flight, WATSON 188-196 instruments in variant (phase timers,
site timers, scope timers all print per turn).
TREATMENT-EXECUTED: per-turn lookup seconds from site timers (WATSON 191
wrappers retained in variant) + fit_pool_cut ledger rows counted.
EXECUTES CHECK: _cl_left calls per fit on synthetic step vs candidates
retrieved (same-fit population) at implementation.
REFUTER: as in DECIDES. 30-turn WATSON 180 gate remains the later settle.
Goal slot: plumbing-freedom (+ library-leverage).

OUTCOME (this commit): REFUTER FIRED on clause (b) — cap inert at K=64.
Clause (a) passed again (U14 red-first green, full suite + ruff green with
cap on). Guaranteed panel attempt 1 (NB_TRAIN_S=300, single-flight held):
work_unified_20261219_112436 — slow turn GUARANTEED and occurred: turn3
close 312.51s, lookup_unit 4314 calls/209.101s (vs 192.252s baseline —
not halved, slightly up; game-state variance across pilots declared).
fit_pool_cut rows in pilot ledger: 0 — the cap never bound because
per-fit _cl_left counts sit below 64 naturally (best-bound declines most
candidates before _cl_left, tether.py:19209-19216). The cost is 4314
distinct fits x tens of _cl_left evals each, not deep pools per fit.
DECIDES required AND: (a) pass, (b) fail -> refuter. Cap REVERTED
unadopted; tree clean at HEAD + this record. Next design must cut work
per distinct fit (candidate scoring cost itself: _cl_left over history,
or retrieve() ordering quality so fewer candidates are judged), measured
on this guaranteed panel. Seat-script variant retains timers/counters.
