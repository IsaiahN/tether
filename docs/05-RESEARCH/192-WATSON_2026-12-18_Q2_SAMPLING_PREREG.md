WATSON 192 — Q2 sampling-profile pre-registration (WATSON 191 diffuse branch)

STUCK AT: slowest-turn close seconds unattributed — WATSON 191 pilot:
turn3 close 337.58s with mint_at 61.944s (18%), object_kind absent that
turn, ex_settle never fired; ~276s inside _step_body internals unnamed.
cProfile (WATSON 189) inflated absolutes and changed turn economics.

RESIDUAL (effect, per slow turn): share of sampled stacks by named group —
kind (tether _object_kind/_kind/_note_kinds), settle/mint (tether settle
loop + _mint_at), decompose/perceive (garc_world/arc_percept), async-idle
(selectors/asyncio waits), other — on the slowest turn's close phase.
ROUTE: broken-mechanism at the habitat seam; INWARD — instrument the held
pilot seam with a sampling thread (stack summary every 20ms during
runner.turn, variant seat script only; no agent-code change, stride/budgets
unchanged). Sampling overhead declared and bounded by interval; shares
within the turn are the reading, absolutes cross-checked vs WATSON 188
phase totals from the same pilot.
MINT: phi_sampling = sampler thread in the unified pilot variant recording
per-turn stack-sample counts by group, printed with turn_dt/phases/sites.
Guards (product): SUPPORT — 337.58s close measured real; REACHABILITY —
composes from the held runner seam only; NOVELTY — no sampling profile exists.
DECIDES: if the live pilot (NB_TRAIN_S=60, same panel) completes >=3 turns
with samples on every turn AND names a group >=50% of the slowest turn's
close-phase samples -> profile complete; next design pre-reg aims at that
group. Refuter: pilot <3 turns, sampler missing on slowest turn, or top
group <50% (diffuse again — banked; next room is per-slot timers inside
_step_body's settle loop, the last unnamed grain).
PANEL PRECONDITION: live Game, 60s episode, WATSON 188 phase timers +
WATSON 191 site timers in the variant (produced 3-turn episodes twice).
TREATMENT-EXECUTED: per-turn sample counts by group in pilot log; sample
total must bracket the turn's close seconds at 20ms cadence (order check).
SINGLE-FLIGHT: pilot must not overlap a scheduled contact run (WATSON 169
audit #8 junction race) — check summary.log tail stamp before launching.
REFUTER: as in DECIDES. No capability claim settled by profiling.
Goal slot: plumbing-freedom.

OUTCOME (this commit): DIFFUSE branch banked. Live sampling pilot
work_unified_20261218_232434 (single-flight held: contact 231943 finished
before launch): turn1 8.27s samples{other31, decompose34, kind125};
turn2 40.77s {decompose241, kind439, other270, settle-mint1}; turn3
755.61s {other11397, decompose3418, settle-mint990, kind369} of 16174
samples (other 70.5%, decompose 21.1%, settle-mint 6.1%, kind 2.3%).
DECIDES faced: >=3 turns YES; slowest-turn profile YES; >=50% group is
"other" (unclassified) — not a design target, so the actionable reading is
diffuse: decompose is the largest NAMED group at 21%, no actionable group
reaches 50%. Sampler overhead declared: turn3 wall 755.61s vs 284-338s in
unprofiled pilots (20ms stack walks contend during dense loops), so shares
within the turn are the reading, absolutes do not transfer. Next room per
the pre-reg diffuse branch: per-slot timers inside _step_body's settle
loop (the last unnamed grain), or classifier refinement for "other" stack
tops (tether perceive/settle internals not matching name substrings).
Seat-script variant retains sampler+site timers; repo tree unchanged.
