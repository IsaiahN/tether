WATSON 187 — Q2 stride-8 refuted by its pilot (WATSON 186 DECIDES faced exactly); cost-split profile is the next room

RESIDUAL: per-turn wall time on presented game frames (WATSON 185: turn3
309.13s at stride 4, episode expired at 3 turns).
CHANGE TRIED (this tick, reverted on refuter): _coarsen centre-sample every
8th pixel (offset 4) after unchanged 32-band quantization. Red-first U11:
stride-4 frame 728 slots RED -> stride-8 measured 256 slots GREEN (<350 gate);
targeted tests + ruff green.
GROUND EVENT: live closed-loop pilot, unified variant notebook via run_local,
NB_TRAIN_S=60, work_unified_20261218_182025, HEAD d51bbdcb + stride-8 working
tree. Instrument: pilot turn_dt lines + sent log + ledger reasons.
Population: one live local Game episode. Arms: stride-8 coarsening +
prepare_step entry. MODE: grounded (live contact).
PANEL PRECONDITION: met (same panel as WATSON 180/185).
TREATMENT-EXECUTED: turn1 2.29s ArrowUp score=0; turn2 7.04s Space score=0;
turn3 24.50s ArrowLeft score=0; turn4 91.53s ArrowRight score=46; sent 3,
closed=3, cell 195.4s, episode expired at 4 turns.
REFUTER FACED (WATSON 186 DECIDES clause by clause): >=30 turns — NO (4);
Space within 5 — YES (turn 2); screen.score > 0 — YES (46 at turn 4, first
unified-pilot score reading); no turn >60s — NO (turn4 91.53s). REFUTER FIRED.
READING: stride 8 cuts the turn-3 close ~12x (309.13s -> 24.50s) and the
agent now reaches a positive screen score live — but cost grows again by
turn 4 as the game state fills (91.53s), and the episode still expires in
single-digit turns. Slot count alone is not the whole cost driver; the
remaining seconds sit in phases this panel cannot separate (per-turn totals
only). Two refuted constants (budget, stride) in a row is the signal to stop
guessing knobs and profile.
DISPOSITION: stride-8 change REVERTED (adopt-condition unmet); tree clean at
HEAD + this record. Synthetic U11 result (256 < 350) stands as a wiring
reading, MODE=specified, not adoption evidence.
END-OF-SEARCH (Q2 room): still-open. Next room (named in WATSON 186):
cost-split profile — instrument close/decompose vs prepare phases with
per-phase timers on a live pilot, then pre-register the change the measured
seconds actually point at. Goal slot: plumbing-freedom.
CARRIED METHOD: when two knob-turns fail the same pilot gate, stop turning
knobs; buy the instrument that splits the cost before the next design.
