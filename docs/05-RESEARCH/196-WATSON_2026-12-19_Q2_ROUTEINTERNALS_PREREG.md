WATSON 196 — Q2 ROUTE-internals design pre-registration (WATSON 195 outcome branch)

STUCK AT: ROUTE@run:5190 201.738s in ONE entry on the slowest turn
(WATSON 195 pilot, close 291.15s). The entry is the _in_step("ROUTE")
decorator (tether.py:5189-5191) around Agent.route (tether.py:20019) —
the whole per-slot routing loop is inside it, so scope grain cannot say
which per-slot work eats the seconds.

RESIDUAL (effect, per slow turn): seconds by sub-site inside route() —
_lookup_unit, _library_fit/_fit_counted, _persists, per-slot led.record,
and the residual loop body itself (cap.head/_cap_due/boundary classify) —
counted per routing occasion (slots routed that turn).
ROUTE: broken-mechanism at the habitat seam; INWARD — time the held route()
sub-sites from the pilot seam (wrap Agent._lookup_unit, Agent._library_fit,
Agent._persists if present as methods, and led.record calls made while
route() is on the stack), no core change, no knob change.
MINT: phi_routeinstr = per-sub-site {calls, seconds} for one route() call,
printed by the pilot variant. Guards (product): SUPPORT — ROUTE 201.738s
in one entry measured real; REACHABILITY — composes from held route() seams
only; NOVELTY — no per-sub-site route timers exist. Consumer named: pilot
print + this record; nothing in the agent reads them.
DECIDES: if the live pilot (NB_TRAIN_S=60, same panel, single-flight)
completes >=3 turns with sub-site timers on the slowest turn's route() AND
names one sub-site >=50% of ROUTE-scope seconds -> profile complete; next
design pre-reg aims at that sub-site. Refuter: pilot <3 turns, timers
missing, or top sub-site <50% (diffuse again — banked; next room is
per-slot timers inside the loop body at line grain).
PANEL PRECONDITION: live Game, 60s episode, WATSON 188-195 instruments in
HEAD/variant (3-turn episodes in 5 of 6 recent pilots).
TREATMENT-EXECUTED: per-turn route sub-site seconds in pilot log; sub-site
sum must bracket ROUTE scope seconds from WATSON 195 timers (order check).
EXECUTES CHECK at implementation: sub-site calls per route() on a synthetic
step vs slots routed that step (same-site populations, ratios reported).
REFUTER: as in DECIDES. No capability claim settled by profiling.
Goal slot: plumbing-freedom.
