WATSON 103 — the per-game ledger instrument failed its refuter (2026-11-28)

WATSON 102 named the refuter: if v5's kernel output lacked `garc_game_ledger.jsonl`, or the file
held only the rehearsal's rows, the scorer's process does not share the notebook's Agent/writing
path and the instrument must move.

Fetched the single file from v5's output with `--file-pattern garc_game_ledger` (429 on the listing,
file landed). Result: 99 rows, keys exactly the ledger fields, **games 1 and 2 only**, elapsed
0.2–19.8 s, all `sequence`/Space, 57 credits. That is the 20 s training pass, not the 32 scored
games. The instrument is REFUTED as a window onto the scorer.

So the per-game diagnosis asked for by the heartbeat remains BLOCKED by measurement, not by the
agent. We still cannot separate "zero acts" games from "acts but no score" games on the scored set.
WATSON 99's 43 credits and this file's 57 are both rehearsal evidence; neither is ground about the
public 16. The pooled 0.007 remains uninterpretable at the per-game level.

WHY (read from the harness source, fetched as single files from competition data -- no 774 MB
download): `kaggle_evaluation/gga/gga_inference_server.py::run_local_gateway` writes a PLACEHOLDER
`submission.parquet` when `KAGGLE_IS_COMPETITION_RERUN` is false, and its docstring is explicit that
placeholder rows exist only to make the personal notebook version submittable. The notebook's
training cell (`RERUN or NB_TRAIN`) therefore runs in the personal version and writes the 99 ledger
rows; the scored rerun is a SEPARATE execution. Kaggle exposes the personal version's kernel output
through `kernels output`, not the rerun's. So no instrument that writes to `/kaggle/working` can
show the scorer's per-game behaviour, whatever path it uses. The measurement block is structural.

CONFIRMED FROM THE PROTOCOL (gga/protocol.py, read this tick as a single downloaded file):
`Observation` declares image, elapsed_s, frames, info, last_action, history -- **no score or reward
field**. `info` carries the brief and limits (fps, grid_frames, watchdog_frames, max_keys,
max_steps) for sample games only, never a progress value. So the agent cannot read the game's own
counter even in principle; pixel change is its only signal. The scalar leaderboard score is the
sole ground a participant gets, per game only inside Kaggle's rerun.

WHAT WOULD UNBLOCK IT: a per-game scalar from the harness's own scoring channel, or a competition
host that publishes per-game rows. Not available to participants here. Do not guess a path or read
a game id into a decision.

STATUS: left UNCOMMITTED on purpose. Focus seat is at STALL 5; the project rule forbids manufacturing
an L1 to clear it. This record lands with the next genuine agent change.

FIGURE CENSUS: Fig 10 (a verifier denied the evidence), Fig 9 (a null at a link is a block),
Fig 2 (provenance is not ground).
