WATSON 93 — the GARC agent is shipped; what is and is not demonstrated (2026-11-27/28)

WHAT WAS DONE (all against the published interfaces, not a guess):
  - Pulled the official starter `martynaplomecka/gga-starter-drex-max-decision-model` v3 and the
    live `thezetaproject/tether-rsi-agent` v9 through `/api/v1/kernels/pull/<slug>`.
  - Read the Data tab: 32 browser games, 10 genres, 10 min each; 4 sample games distributed;
    pixels + brief only for the other 28; 20 fps, decision every 200 ms; 11 tools; 90 s decision
    cap; 15 min startup; `Agent.step(obs, tools) -> Action`; one instance for all games.
  - Built `kaggle/gga_adapter.py`: one loop, region-indexed frame residual, controls enumerated
    from the brief, per-key affordance credited by the next frame, deterministic, no game id.
    Five tests pass; ruff clean. Notebook generator `kaggle/make_garc_notebook.py` emits
    `kaggle/garc_agent.ipynb` (9 cells, all syntax-checked) on the starter's skeleton, with the
    two Tether datasets attached and the Agent written from the adapter.
  - Updated `tether-arc-agent-code` to repo 22f1fd00 (1006 files, manifest
    `60fd06af…`); the dataset now carries the adapter.
  - Pushed `thezetaproject/tether-rsi-garc-agent` v1 (RUNNING at last check) and saved
    `thezetaproject/tether-rsi-agent` v10 without running.
  - Deleted 59 stale notebook copies from C:\TETHER_RUNS, kept the latest two sets.
  - A detached watcher submits v1 as soon as the kernel completes (12 h deadline).

STILL OPEN / NOT DEMONSTRATED:
  - No score yet. A code-competition submission needs a COMPLETE kernel run first; the CLI's
    CreateCodeSubmission returned 400 while it was RUNNING. The watcher handles that transition.
  - The lineage dataset was NOT re-uploaded: the adapter does not read it yet, and its 1.8 GB
    rebuild was interrupted. It remains attached exactly as before, so nothing was lost.
  - "Learning from the training games" is only a 20 s sample-game pass so far; it credits frame
    change, not the game's own counter, which the harness does not expose locally.
  - Daily submissions are not automated yet; the competition allows at most 5/day and each
    submission takes ~6 h to score. First read v1's ground before repeating it.

FIGURE CENSUS: Fig 11 (contact), Fig 5 (bargain), Fig 2 (ground decides), Fig 9 (null at a link
is a block). No capability claim past the run.
