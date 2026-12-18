WATSON 185 — Q2 budget branch REFUTED by its pilot (WATSON 180 DECIDES faced exactly)

RESIDUAL: per-turn wall time on presented game frames (phase B: turn1 9.56s,
turn2 Space 48.29s, turn3 close 323.88s, episode expired at 3 turns).
CHANGE TRIED (this tick, reverted on refuter): factory default
Config(work_budget=5000, budget=4000) — the ARC wire constants — red-first
U10 (15000 RED -> GREEN), targeted tests + ruff green.
GROUND EVENT: live closed-loop pilot, unified variant notebook via
run_local, NB_TRAIN_S=60, work_unified_20261218_175037, HEAD c3563077 +
budget change in the working tree (variant imports garc_factory from the repo).
Instrument: pilot turn_dt lines + sent log + ledger reasons. Population: one
live local Game episode. Arms: coarsened perception (WATSON 178) + budget
constants. MODE: grounded (live contact, not playback).
PANEL PRECONDITION: met (live Game, 60s episode, coarsened perception in HEAD).
TREATMENT-EXECUTED: turn_dt 1: 8.22s ArrowLeft score=0; turn_dt 2: 39.93s
ArrowRight score=0; turn_dt 3: 309.13s ArrowUp score=0; sent 2 presses,
closed=2, cell total 431.3s, episode expired at 3 turns. screen.score slot
presented (value 0 throughout, never >0).
REFUTER FACED (WATSON 180 DECIDES, clause by clause): >=30 turns — NO (3);
Space within 5 turns — NO (never tried; episode ended turn 3); screen.score
>0 — NO (0 all turns); any turn >60s — YES (309.13s). REFUTER FIRED.
READING: the ARC budget constants do not bound this step's cost (309s vs the
323.88s phase-B measurement at default 15000 — the work_budget-gated walks
are not where the turn-3 seconds go; close+prepare over the presented frame
dominates). Two pilots agree turn-3 cost is ~310-324s regardless of budget.
Space absence is n=1 (phase B found it turn 2); the cost clause is not.
DISPOSITION: budget change REVERTED (not adopted; DECIDES adopt-condition
unmet). Tree clean at HEAD + this record.
END-OF-SEARCH (Q2 room): still-open. The budget-alone sub-search is closed
negative; the next room is WATSON 180's named fallback — stride-8 coarsening
(board 80x80) as a SEPARATE pre-registered change (plumbing-freedom slot),
never stacked into this tick. Its panel must first split turn-3 cost
(close/decompose vs prepare phases) so the next design aims at the measured
seconds, not at another guessed constant.
CARRIED METHOD: a budget constant imported from a smaller-board wire does
not transfer as a wall-time bound; price the step where the seconds are
measured before importing the next constant.
