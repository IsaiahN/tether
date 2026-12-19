WATSON 189 — Q2 close-internals profile pre-registration (WATSON 188's named next grain)

STUCK AT: the close phase inside agent.step — 283.46s of the 284.03s slow
turn (WATSON 188 profile pilot, work_unified_20261218_185037). Prepare,
present and choose together cost <1%. Two knob-turns (budget, stride) already
refuted at this seam (WATSON 185/187); the next design needs the close split.

RESIDUAL (effect, per slow turn): seconds inside close spent by (a) perceive/
decompose over the presented frame, (b) settle/mint walks over bound slots,
(c) anything else cumulative. Named by function, not by guess.
ROUTE: broken-mechanism at the habitat seam; INWARD — instrument the held
runner turn with cProfile in the pilot variant (seat script), no agent-code
change, no knob change (stride 4, default budgets, HEAD panel).
MINT: phi_closeprofile = cProfile around runner.turn in the unified pilot
variant, printing top cumulative functions per turn alongside the WATSON 188
phase timers. Guards (product): SUPPORT — 283.46s close measured real;
REACHABILITY — composes from held seams (runner.turn) only; NOVELTY — no
function-level split exists. cProfile overhead is declared: it inflates
absolute seconds, so shares within the turn are the reading, not absolutes.
DECIDES: if the live pilot (NB_TRAIN_S=60, same panel) completes >=3 turns
with a profile printed for the slowest turn AND one function (or one
module-level group named in advance: decompose/perceive vs settle/mint)
holds >=50% of that turn's cumulative time -> profile complete; the next
design pre-reg aims at that function/group. Refuter: profile missing on the
slowest turn, or pilot <3 turns, or top share <50% (diffuse cost — banked as
a finding; next room is then per-slot settle instrumentation inside tether).
PANEL PRECONDITION: live Game, 60s episode, timers from WATSON 188 in HEAD
(produced 3-turn episodes with a 284s turn twice by phase).
TREATMENT-EXECUTED: per-turn phase lines + profile top-15 lines printed for
the slowest turn in the pilot log; a pilot without profile output is
treatment-absent, not a pass.
REFUTER: as in DECIDES. This profile settles no capability claim.
Goal slot: plumbing-freedom.

OUTCOME (this commit): REFUTER FIRED on the turn-count clause. Live pilot
work_unified_20261218_201953 (cProfile in the pilot variant only; no repo
code changed): turn1 28.89s {present 2.95, close 0, prepare 24.36, choose
0.11}; turn2 90.39s {present 0.07, close 34.40, prepare 55.28, choose 0.45};
episode expired at 2 turns (DECIDES required >=3). Slowest-turn profile
(89.98s cumulative, cProfile-inflated): asyncio _run 51.07s cum (incl.
selectors.select 39.25s idle waiting on the browser/game), tether.py:10477
<genexpr> 40.69s cum / :10492 <genexpr> 39.30s / :10461 (_kind) 38.60s /
:3484 (_object_kind) 38.47s — one nested call chain, 43% of turn cumulative,
no single function >=50%. Decompose-side functions (arc_percept/garc_world)
do not appear in the top 8. Reading (MODE=specified for shares, grounded for
turn existence): the close/prepare seconds concentrate in tether kind
classification over presented objects plus async idle while the run waits;
cProfile overhead itself changed the turn economics (turn1 prepare 24.36s
vs 6.06s unprofiled), so absolutes do not transfer — shares within the turn
are the reading. Next room per the pre-reg diffuse branch: per-slot settle
instrumentation inside tether (timers at the _kind/_object_kind site and
the settle loop), or a lower-overhead sampling profile. Seat-script pilot
variant retains cProfile printing; repo tree unchanged by this profile.
