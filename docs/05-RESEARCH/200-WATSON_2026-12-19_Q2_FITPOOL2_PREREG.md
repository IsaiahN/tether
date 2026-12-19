WATSON 200 — Q2 fit-pool cap retry pre-registration (panel-guaranteed slow turn)

STUCK AT: per-fit candidate work in _library_fit's judge loop — lookup_unit
chain 192.252s / 4314 calls on the WATSON 196 slowest turn. The WATSON 198
pool-cap attempt refuted on panel incapacity (pilot expired at 2 turns, no
slow turn to measure), never on the mechanism itself.

RESIDUAL (effect, per slow turn): _cl_left evaluations per fit x seconds,
4314 fits/turn at ~45ms each on the measured slow turn.
ROUTE: broken-mechanism at the habitat seam; INWARD — retry the WATSON 198
cap (K=64 _cl_left evaluations per fit, excess owed via walk_cut machinery,
nothing discarded) with a panel that guarantees the comparable slow turn.
MINT: phi_fitpool2 = same cap as WATSON 198, reimplemented identically
(counter in _judge, break at cap, fit_pool_cut owed row). Guards (product):
SUPPORT — 192.252s measured; REACHABILITY — held walk/owed machinery;
NOVELTY — cap not in HEAD (reverted unadopted, WATSON 198).
DECIDES: (a) synthetic equivalence as WATSON 198 (suite green; U14 cap0
owed-not-dropped; <=K winner identical); (b) live pilot with SLOW-TURN
GUARANTEE: up to 3 pilot attempts (NB_TRAIN_S=60, single-flight) until one
produces a >60s close turn; on that turn lookup_unit seconds must drop
>=50% vs 192.252s baseline with capped fits still returning owed+best-so-far
rows. Refuter: any different term bound on <=K fixtures, owed slot dropped,
3 pilots with no >60s turn (panel-incapable, banked as such), or lookup
seconds not halved on the guaranteed slow turn.
PANEL PRECONDITION: slow-turn guarantee procedure above (the WATSON 198
panel produced 2-turn episodes twice — this pre-reg prices that in).
TREATMENT-EXECUTED: per-turn lookup seconds from site timers (WATSON 191
wrappers in variant) + fit_pool_cut rows in pilot ledger.
EXECUTES CHECK: _cl_left calls per fit on synthetic step vs candidates
retrieved (same-fit population) at implementation.
REFUTER: as in DECIDES. 30-turn WATSON 180 gate remains the later settle.
Goal slot: plumbing-freedom (+ library-leverage).

OUTCOME (this commit): PANEL-INCAPABLE banked — refuter fired on the
guarantee clause. Clause (a) passed again (U14 red-first green, full
suite + ruff green with cap on). Three pilot attempts (single-flight
held; contact 094944 finished before attempt 2): attempt1
work_unified_20261219_095524 — 2 turns, max close 32.14s; attempt2
work_unified_20261219_095914 — 2 turns, max close 35.63s; attempt3
work_unified_20261219_100307 — 2 turns, max close 31.84s. No >60s close
turn occurred in any attempt: episodes now expire at 2 turns because
turn-1/2 prepare+object_kind (~27-30s) consume the 60s game clock before
a slow turn-3 close can exist. Lookup-halving vs 192.252s is therefore
UNMEASURED, not false. Cap REVERTED unadopted; tree clean at HEAD + this
record. Reading: the guarantee procedure itself revealed the binding
constraint moved — with the cap on, turn-2 prepare (object_kind 26-30s)
is what kills the episode before routed-fit cost can accumulate. Next
panel must guarantee the slow turn by construction (longer episode
NB_TRAIN_S or a state-seeded pilot reaching a many-slot frame), or the
cap question stays panel-incapable regardless of mechanism. Seat-script
variant retains timers/counters; repo unchanged by this attempt.
