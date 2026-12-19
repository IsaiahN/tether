WATSON 195 — Q2 MINT-scope internals pre-registration (WATSON 194 outcome branch)

STUCK AT: MINT scope seconds between _mint_at calls — slowest turn MINT
scope 409.463s of 704.59s close (58.1%, WATSON 194 pilot), while the _mint_at
site timer itself is only 59.164s (4556 calls). The walk between calls
(_rank_mints, deferred-mint handling, seed-outcome recount, per-slot ledger
records at tether.py:32283-32395) is the unattributed mass.

RESIDUAL (effect, per slow turn): seconds by MINT sub-site inside the MINT
scope — keyed by the first tether.py frame on the stack at scope entry
(stack-walk key, fixing WATSON 194's _getframe(1) wrapper artifact that
collapsed every site to @141).
ROUTE: broken-mechanism at the habitat seam; INWARD — refine the held
_step_scope timer key at the pilot seam (no core change, no knob change).
MINT: phi_mintinternals = scope timers keyed (scope, first-tether-frame
function+line) printed per turn. Guards (product): SUPPORT — MINT 409.463s
measured real; REACHABILITY — composes from held _step_scope seam only;
NOVELTY — no sub-site scope timers exist. Consumer named: pilot print +
this record; nothing in the agent reads them.
DECIDES: if the live pilot (NB_TRAIN_S=60, same panel, single-flight vs
contact runs) completes >=3 turns with site-keyed timers on the slowest
turn AND names one MINT sub-site >=50% of MINT-scope seconds -> profile
complete; next design pre-reg aims at that sub-site. Refuter: pilot <3
turns, timers missing, stack-walk key still collapsed (all sites one line),
or top sub-site <50% (diffuse again — banked; next room is per-slot timers
inside the mint_at body itself).
PANEL PRECONDITION: live Game, 60s episode, WATSON 188/191/193/194
instruments in HEAD/variant (3-turn episodes in 4 of 5 recent pilots).
TREATMENT-EXECUTED: per-turn scope-site seconds in pilot log; MINT sub-site
sum must bracket MINT scope seconds from WATSON 193/194 timers (order check).
EXECUTES CHECK at implementation: MINT scope entries per site on a synthetic
step vs same-site populations (sites fire 0-2x per step; _mint_at per slot).
REFUTER: as in DECIDES. No capability claim settled by profiling.
Goal slot: plumbing-freedom.
