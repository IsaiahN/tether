WATSON 191 — Q2 per-slot settle instrumentation pre-registration (WATSON 189 diffuse branch)

STUCK AT: close-phase seconds at tether kind-classification/settle sites —
cProfile pilot (WATSON 189 outcome): slowest turn 89.98s cumulative with
tether.py:10477/10492 <genexpr> + :10461 (_kind) + :3484 (_object_kind) one
nested chain at ~43% cumulative, asyncio select idle 39.25s, decompose-side
absent from top-8; cProfile overhead itself inflated prepare (24.36s vs
6.06s unprofiled), so absolutes do not transfer.

RESIDUAL (effect, per slow turn): seconds by site inside close —
kind classification (_object_kind/_kind calls), settle loop over bound
slots, mint walks — counted per call-site population, same-site denominators.
ROUTE: broken-mechanism at the habitat seam; INWARD — instrument the held
core sites with lightweight timers (no cProfile), no knob change (stride 4,
default budgets), no pilot-variant monkeypatching of nested functions.
MINT: phi_settleinstr = optional per-site timers in tether.Agent recording
{calls, seconds} at _object_kind and the settle loop, exposed read-only for
the pilot print (consumer named: pilot variant + this record; nothing in
the agent reads the timers). Guards (product): SUPPORT — 283.46s close /
43% _kind chain measured real; REACHABILITY — composes from held sites only;
NOVELTY — no per-site timers exist. Timer overhead declared via an unprofiled
control turn in the same pilot (timers on vs the WATSON 188 phase totals).
DECIDES: if the live pilot (NB_TRAIN_S=60, same panel) completes >=3 turns
with per-site timers present on the slowest turn AND one site/group holds
>=50% of close-phase seconds that turn -> instrumentation complete; the next
design pre-reg aims at that site. Refuter: timers missing, pilot <3 turns,
or no site >=50% (diffuse again — banked; next room is sampling profile).
PANEL PRECONDITION: live Game, 60s episode, WATSON 188 timers in HEAD
(produced 2-4 turn episodes; >=3 turns met in 2 of 3 recent pilots).
TREATMENT-EXECUTED: per-turn phase lines + per-site timer lines in pilot log;
U13 synthetic asserts timer keys/counts after one step (wiring, MODE=specified).
EXECUTES CHECK (before building into sites): count _object_kind and settle
loop calls on a real step against their same-site populations — called is
not has-occasions; report ratios in the pre-reg implementation tick.
REFUTER: as in DECIDES. No capability claim is settled by instrumentation.
Goal slot: plumbing-freedom.

OUTCOME (this commit): REFUTER FIRED on the dominant-site clause (diffuse
branch). EXECUTES CHECK first (synthetic, MODE=specified): _object_kind
4 calls turn1 / +4 turn2 / +0 turn3 at 26-68 slots; _mint_at 6 calls by
turn3; _ex_settle 0 on replay steps. Live pilot
work_unified_20261218_215025 (timers at the pilot seam — tether module
global + Agent method wrappers in the variant; no core code changed):
turn1 8.33s sites{object_kind 2158 calls/5.824s} phases prepare 6.14s;
turn2 41.04s sites{object_kind 2158/17.145s} close 23.18s (object_kind =
74% of close); turn3 338.15s sites{mint_at 4314/61.944s} close 337.58s
(mint_at = 18% of close). ex_settle never fired. DECIDES: >=3 turns YES;
timers present slowest turn YES; >=50% site on slowest turn NO (mint_at
18%; ~276s of close unattributed by these three sites). REFUTER FIRED.
Reading: kind classification dominates the turn-2 close, minting is a real
but minority term on the slowest turn, and most of the slowest close sits
in still-uninstrumented _step_body internals (perceive/decompose/settle
loops beyond the three sites). Next room per the diffuse branch: sampling
profile (low-overhead) or per-slot timers inside _step_body's settle loop.
Seat-script variant retains site timers; repo tree unchanged by this profile.
