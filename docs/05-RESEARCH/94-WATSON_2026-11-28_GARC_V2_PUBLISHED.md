WATSON 94 — the shipped GARC notebook is v2, not v1 (2026-11-28)

v1 failed at 125 s on Kaggle. Its logs (read from the public Logs tab) show the code dataset copied
and checked (1006 files) and the lineage dataset copied (500 output files) before the traceback:
`TETHER_KAGGLE_LINEAGE.json` is `{"head":"edfe475c7e5ff724","names":950,...}` -- the count key is
`names`, while my `_dataset` helper read `files`. Fixed: `expected = meta.get('files', meta.get('names'))`.

A second collision was removed before v2: `kaggle/` is also Kaggle's own SDK package name, so the
adapter is loaded by file path with `importlib.util.spec_from_file_location`, not by package import.

Kaggle refused to overwrite the failed v1 (`409 SaveKernel`), so the corrected notebook was
published as a NEW kernel: `thezetaproject/tether-rsi-garc-agent-v2`, version 1, status RUNNING.
Its pulled source was checked to contain BOTH fixes. A detached watcher (`watch_garc_agent_v2.ps1`)
submits version 1 to `generalist-gaming-agent` as soon as the run reports COMPLETE.

The earlier `tether-rsi-garc-agent` v1 stays as the record of the failed attempt; it is dead, not
submitted. `thezetaproject/tether-rsi-agent` v10 (ARC) was saved without running.

Lineage dataset was NOT re-uploaded: `build_lineage.py` refused T0E's head against the expected
`edfe475c7e5ff724`, and the agent does not read lineage content yet. No content was lost.

No score yet. First ground reading will be the competition leaderboard after the submission runs
(~6 h). Daily submissions are deliberately NOT automated until v2's ground is read.

FIGURE CENSUS: Fig 2 (ground decides), Fig 9 (a null at a link is a block), Fig 11 (contact).
