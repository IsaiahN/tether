WATSON 194 — Q2 ROUTE-site timers pre-registration (WATSON 193 outcome branch)

STUCK AT: ROUTE scope 209.088s in ONE entry on the slowest turn (WATSON 193
pilot turn3, close 299.34s). The two ROUTE sites in _step_body
(tether.py:32072 reset_adjacent_refused, :32082 no_action) wrap single
led.record calls and _step_scope itself is cheap (tether.py:5255) — so the
209s is inside one entry's body or the entry came from a caller outside
that range. Scope name alone cannot say which.

RESIDUAL (effect, per slow turn): seconds by (scope, caller-site line)
inside close — the ROUTE entry's file:line and what it wraps.
ROUTE: broken-mechanism at the habitat seam; INWARD — refine the held
_step_scope timer key from scope-name to (scope, caller lineno) at the
pilot seam (sys._getframe(1) in the wrapper), no core change, no knob change.
MINT: phi_sitescopes = per-(scope,line) accumulated seconds+calls per turn,
printed by the pilot variant. Guards (product): SUPPORT — ROUTE 209.088s in
one entry measured real; REACHABILITY — composes from the held _step_scope
seam only; NOVELTY — no site-keyed scope timers exist. Consumer named:
pilot print + this record; nothing in the agent reads them.
DECIDES: if the live pilot (NB_TRAIN_S=60, same panel, single-flight vs
contact runs) completes >=3 turns with site-keyed timers on the slowest
turn AND names one (scope,line) site >=50% of close seconds -> profile
complete; next design pre-reg aims at that site's body. Refuter: pilot
<3 turns, timers missing on slowest turn, or top site <50% (diffuse below
scope grain — banked; next room is line-level sampling inside that site).
PANEL PRECONDITION: live Game, 60s episode, WATSON 188/191/193 instruments
in HEAD/variant (3-turn episodes in 4 of 5 recent pilots).
TREATMENT-EXECUTED: per-turn scope-site seconds in pilot log; site-keyed
sum must bracket close seconds (order check); the ROUTE entry count and its
line are printed verbatim.
EXECUTES CHECK at implementation: wrapper counts per (scope,line) on a
synthetic step vs same-site populations (ROUTE sites fire 0-1x per step).
REFUTER: as in DECIDES. No capability claim settled by profiling.
Goal slot: plumbing-freedom.

OUTCOME (this commit): PROFILE COMPLETE at scope grain; site-line key
refuted as an instrument. EXECUTES CHECK (synthetic): _step_scope fires
per close step (PERCEIVE x4, ROUTE x1, ACCEPT x2, MINT x6-10, SETTLE x3).
Live pilot work_unified_20261219_022124 (single-flight held; site-keyed
scope timers at the pilot seam, no core change): turn1 scopes {} (no
close); turn2 close 21.70s {PERCEIVE@141 11.225, MINT@141 9.581, ROUTE@141
0.374}; turn3 close 704.59s {MINT@141 409.463 (58.1%), ROUTE@141 218.528
(31.0%), ACCEPT@141 63.292, PERCEIVE@141 13.397}. DECIDES: >=3 turns YES;
slowest-turn dominant scope MINT >=50% YES (58.1% of close). But the
caller-line key collapsed: every site printed @141 (the wrapper's own
contextmanager frame), so line grain did not discriminate the four MINT
sites (tether.py:32380/32385/32392/32395) — site-line instrument refuted,
scope grain complete. Cross-check with WATSON 191 site timers same pilot:
mint_at 4556 calls/59.164s sits INSIDE the 409.463s MINT scope — most MINT
scope time is the mint-walk code between _mint_at calls, not _mint_at
itself; object_kind (turn3: 2268 calls/17.346s) is minor on the slow turn.
Next design pre-reg aims at MINT-scope internals (the walk between
_mint_at calls) with site timers keyed by walking the stack to the first
tether.py frame instead of _getframe(1). Seat-script variant retains
timers; repo tree unchanged by this profile.
