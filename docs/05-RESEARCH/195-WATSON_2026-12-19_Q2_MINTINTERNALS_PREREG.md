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

OUTCOME (this commit): PROFILE COMPLETE at both grains — DECIDES met.
EXECUTES CHECK (synthetic): _step_scope fires per close step (PERCEIVE x2-4,
ROUTE x1, ACCEPT x2, MINT x6-10, SETTLE x3). Live pilot
work_unified_20261219_035112 (single-flight held; stack-walk site keys at
the pilot seam, no core change): turn2 close 21.57s {PERCEIVE@run:5190
11.225, MINT@_step_body:32392 9.301, ROUTE@run:5190 0.384}; turn3 close
291.15s {ROUTE@run:5190 201.738 (69.3% of close), ACCEPT@_step_body:32283
58.295, MINT@_step_body:32392 17.686, MINT@_mint_in_step:28592 0.151 (4314
calls), PERCEIVE@run:5190 12.533}. DECIDES: >=3 turns YES; timers present
YES; top MINT sub-site _step_body:32392 = 99% of MINT-scope seconds YES.
Larger finding: the close-dominant site this turn is ROUTE@run:5190
(201.738s, one entry) — likely the routed-slots pass entered from run()
rather than the two ledger-record ROUTE sites at :32072/:32082, which the
stack-walk key now separates by caller function:line. Next design pre-reg
aims at ROUTE@run:5190's body first, MINT@32392 second. Site-keyed timers
retained in the variant; repo tree unchanged by this profile.
