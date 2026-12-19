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
