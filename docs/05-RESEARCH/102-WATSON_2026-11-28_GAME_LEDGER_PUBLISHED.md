WATSON 102 — the per-game ledger instrument is published (2026-11-28)

`thezetaproject/tether-rsi-garc-agent-v5-game-ledger` v1 is RUNNING. It uses the corrected adapter
(WATSON 97/99) and the notebook cell that writes `garc_game_ledger.jsonl` from the scorer's own
Agent on every decision (WATSON 101). A detached watcher will submit it on COMPLETE.

Submissions so far: v3 ref 59049978 = 0.007 (rank 583/603); v4 ref 59071385 PENDING. The v4 score
is the next ground reading; the v5 score is the first one whose per-game ledger can be inspected.

WHAT WOULD REFUTE THE INSTRUMENT: the v5 kernel output has no `garc_game_ledger.jsonl`, or the
file has only the rehearsal's rows -- then the scorer's process does not share /kaggle/working and
the instrument must move to whatever path the harness persists.

No score claim beyond v3. The instrument is not a finding until its rows exist.
