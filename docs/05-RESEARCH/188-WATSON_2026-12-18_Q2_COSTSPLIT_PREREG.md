WATSON 188 — Q2 cost-split profile pre-registration (WATSON 187's named next room)

STUCK AT: per-turn cost on game frames, unlocated by phase — stride-4 turn3
309.13s, stride-8 turn4 91.53s (WATSON 185/187 pilots, per-turn totals only).
Two knob-turns refuted; the next design needs the measured seconds split.

RESIDUAL (effect, per turn): wall seconds spent in (a) present/queue,
(b) close step (agent.step on the previous press — perceive/decompose/settle),
(c) prepare_step (pre-choose phases), (d) choose+translate, on the slow turn.
ROUTE: broken-mechanism at the habitat seam; INWARD — instrument the held
runner phases, no import, no knob change (stride stays 4, budgets stay default).
MINT: phi_profile = per-phase timers in UnifiedGarcAgent.turn recorded as
last_phases {present, close, prepare, choose} seconds per turn, printed by
the pilot variant each turn. Guards (product): SUPPORT — 309.13s/91.53s slow
turns measured real; REACHABILITY — composes from held runner seams only;
NOVELTY — no per-phase timing exists. The timer is diagnostic only: nothing
in the agent reads last_phases (consumer = the pilot print + this record).
DECIDES: if the live pilot (NB_TRAIN_S=60, unified variant, same panel)
completes >=3 turns with phase timers present on every turn AND names a
dominant phase (>=50% share) on the slowest turn -> profile complete; the
next design pre-reg aims at that phase. Refuter: timers missing on any turn,
or pilot <3 turns, or no phase reaches 50% on the slowest turn (cost is
diffuse — also a finding, banked as such).
PANEL PRECONDITION: live Game, 60s episode, stride-4 + prepare_step in HEAD
(the WATSON 185/187 panel, which produced 3-4 turn episodes twice).
TREATMENT-EXECUTED: pilot turn lines carry phase seconds; U12 synthetic
asserts last_phases keys numeric after one turn (wiring, MODE=specified).
SYNTHETIC GATE: U12 red-first (no last_phases) then green.
REFUTER: as in DECIDES. This profile settles no capability claim; it buys
the instrument the next design is aimed by.
Goal slot: plumbing-freedom.

OUTCOME (this commit): U12 red-first (AttributeError) then green; targeted
tests + ruff green. Live profile pilot work_unified_20261218_185037
(stride-4 panel, timers on): turn1 8.47s {present 1.78, close 0, prepare
6.06, choose 0.04}; turn2 40.31s {present 0.03, close 21.70, prepare 18.42,
choose 0.16}; turn3 284.03s {present 0.03, close 283.46, prepare 0.31,
choose 0.23}. DECIDES met: >=3 turns, timers every turn, dominant phase on
the slowest turn = close at 99.8% (>=50%). PROFILE COMPLETE. The slow turn's
seconds are in the CLOSE step (agent.step: perceive/decompose/settle over
the presented frame), not prepare/choose/present. Next design room aims at
the close step's internals (decompose vs settle split is the next profile
grain if needed). Timers adopted as diagnostic instrumentation (nothing in
the agent reads last_phases; consumer = pilot print + this record).
