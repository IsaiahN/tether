WATSON 193 — Q2 _step_body scope timers pre-registration (WATSON 192 diffuse branch)

STUCK AT: slowest-turn close seconds unattributed by scope — sampling pilot
(WATSON 192): other 70.5% of samples, decompose 21.1%, settle-mint 6.1%,
kind 2.3%; site timers (WATSON 191): mint_at 18% of slowest close,
object_kind 74% of turn-2 close, ex_settle never fires on replay steps.

RESIDUAL (effect, per slow turn): seconds by _step_body scope (PERCEIVE,
ROUTE, ACCEPT, MINT, IMPORT, SETTLE, REPEAT) inside the close phase, from
the scopes the code already declares (_step_scope sites, tether.py
31968-32494) — the last unnamed grain inside close.
ROUTE: broken-mechanism at the habitat seam; INWARD — time the held scopes
from the pilot seam (wrap Agent._step_scope in the variant; no core change,
no knob change: stride 4, default budgets, timers from WATSON 188/191 kept).
MINT: phi_scopetimers = per-scope accumulated seconds+calls per turn,
printed by the pilot variant. Guards (product): SUPPORT — 337.58s close
measured; REACHABILITY — composes from held _step_scope seams only;
NOVELTY — no per-scope seconds exist. Consumer named: pilot print + record;
nothing in the agent reads scope timers.
DECIDES: if the live pilot (NB_TRAIN_S=60, same panel, single-flight vs
contact runs) completes >=3 turns with per-scope seconds on every turn AND
names a dominant scope >=50% of the slowest turn's close seconds -> profile
complete; next design pre-reg aims at that scope's internals. Refuter:
pilot <3 turns, timers missing on slowest turn, or top scope <50%
(diffuse again — banked; next room is sampling at _step_body line grain or
per-slot timers inside the dominant scope's loop).
PANEL PRECONDITION: live Game, 60s episode, WATSON 188/191/192 instruments
in HEAD/variant (produced 3-turn episodes in 3 of 4 recent pilots).
TREATMENT-EXECUTED: per-turn scope seconds in pilot log; scope sum must
bracket close-phase seconds from WATSON 188 timers (order check, ±25%).
EXECUTES CHECK at implementation: _step_scope calls per scope on a synthetic
step vs same-site populations (scopes fire per step, routed slots per loop).
REFUTER: as in DECIDES. No capability claim settled by profiling.
Goal slot: plumbing-freedom.

OUTCOME (this commit): PROFILE COMPLETE — DECIDES met. EXECUTES CHECK first
(synthetic): _step_scope fires per close step (PERCEIVE x4, ROUTE x1,
ACCEPT x2, MINT x6-10, SETTLE x3 per step; turn1 none — no close). Live
pilot work_unified_20261219_005128 (single-flight held; timers at the pilot
seam wrapping Agent._step_scope, no core change): turn1 scopes {} (no
close); turn2 close 21.58s scopes{PERCEIVE 11.412, MINT 9.459, ROUTE 0.374,
ACCEPT 0.358}; turn3 close 299.34s scopes{ROUTE 209.088 (69.8%), ACCEPT
59.312 (19.8%), MINT 18.246, PERCEIVE 12.786, SETTLE 0.078} — scope sum
~299.5s brackets close (order check pass). DECIDES: >=3 turns YES; timers
every close turn YES; dominant scope ROUTE >=50% of slowest close YES
(69.8%). Reading: the slow turn's seconds sit in ROUTE (the routed-slots
pass at tether.py:32072/32082 — mint-owed sorting/routing over bound slots),
then ACCEPT; PERCEIVE/MINT/SETTLE scopes are minor on the slow turn, and
the WATSON 191 site timers agree in shape (mint_at 55.369s sits inside the
ROUTE/ACCEPT span, object_kind absent on turn 3). Next design pre-reg aims
at ROUTE-scope internals. Seat-script variant retains scope timers; repo
tree unchanged by this profile.
