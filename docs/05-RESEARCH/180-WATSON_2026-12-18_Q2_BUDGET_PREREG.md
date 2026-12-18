WATSON 180 — Q2 remainder pre-registration: a per-turn step budget for the unified agent

STUCK AT: the close step on a game frame -- closed-loop pilot turn 3 (closing the Space
press on the first in-game frame, then prepare+choose) took 323.88 s; the 60 s episode
expired at 3 turns. Turn 1 was 9.56 s, turn 2 (Space discovery) 48.29 s. Coarsening bounded
the slot count (645073 -> 728 on the synthetic RED frame); it did not bound step COST.

PERCEIVE (per slot): residual is per-turn wall time on presented frames: title frames
~10-48 s, first game frame ~324 s. The score/start face is unchanged (Space discovered
turn 2 under prepare_step, WATSON 178 addendum).
ROUTE: broken-mechanism at the budget seam -- the mint walks are gated by Config
work_budget HEADS (default 15000; ARC wires 5000, closure 4000, arc_holdout:471-474), and
a head over thousands of GARC slots costs far more than a head over ARC's ~100 slots, so
the default budget does not bound wall time here. The episode deadline/cut machinery is
rejected for this piece: _cut_step sets _cut permanently (the agent ends), so a per-turn
deadline reset would fight the cap's semantics and litter after_cut rows.

MINT: phi_budget = Config(work_budget=5000, budget=4000) composed into the factory wire
(the ARC wire's own constants, arc_holdout:247-248), bonded (sequence) before every close
step. Guards (product): support -- 323.88 s measured, real; reachability -- the constants
already exist and gate the mint walks (tether.py work_budget stop sites), the factory is
the same wire; novelty -- the factory currently wires Config() defaults (15000).
Acceptance (stated, not computed in bits): the change is two constants in the composition
the agent already pays for; what it removes is unbounded close steps. Bits unpriced;
actions price measured below in seconds and turns.

DECIDES: if a closed-loop local pilot (NB_TRAIN_S=60, unified variant notebook) with the
budget wired completes >= 30 turns within the episode, tries Space within the first 5
turns, and shows screen.score > 0 in its ledger reasons -> adopt (the same constants the
ARC wire uses). If any turn exceeds 60 s, or < 10 turns complete, or Space is never tried
in 30 turns -> refuter fires: bank the negative, and the next design is coarsening stride
8 (board 80x80) as a separate pre-registered change. Not both in one tick.
PANEL PRECONDITION: live local Game (not playback/replay -- user ruling 2026-12-18);
60 s episode; coarsened perception from WATSON 178 already in HEAD.
TREATMENT-EXECUTED: per-turn dt prints from the variant notebook (turn_dt lines), sent log
order, closed count, score slot values in the pilot ledger. A run that never registers
slots presented (screen.score always None) is treatment-absent, not a pass.
REFUTER: as in DECIDES. A pooled Kaggle score is never the refuter.

NOTE (step-1 debt, for the banking tick after next): runs 180000, 000000 and 120001 are
audited only in chat; data.json currently holds 0 scheduled runs because garc_auto.ps1's
keep-last-5 cleanup counts work_unified_* pilot dirs (Q6). Their audits and the landed
0.017 readings (60031017/60040028/60048787 banked in 176/177; 60068012 PENDING) ride the
next record commit after this one.
