WATSON 101 — instrument unblock for per-game GARC evidence

WATSON 100 showed the existing receipts file records only the notebook's 20 s rehearsal (73 rows,
game counter 2, Space), so "group by game" on the scored 16 is impossible with that instrument.
This tick adds a compact per-decision ledger in the generated notebook's Agent cell:
  - written by the SAME Agent instance that answers every `step`, to a literal
    `/kaggle/working/garc_game_ledger.jsonl` path so the scorer's process cannot point it elsewhere;
  - one row per decision: game counter, turn, elapsed_s, act, key, residual, credited, moved,
    baseline, regions -- no id, title or genre, so no game identity enters a decision;
  - `TETHER_GARC_GAME_LEDGER` arm (default on) and an OSError swallow: a record failure must
    never change a decision or end a game.

The notebook generator was regenerated and every code cell syntax-checks. OFF leaves the original
25-turn receipts path unchanged; the added rows are pure record.

The next submission with this notebook will tell us whether the scorer's process actually leaves
the ledger in kernel output. If it does, games with zero acts can finally be separated from games
with acts and no score. Until then this is an instrument, not a finding.

FIGURE CENSUS: Fig 10 (verifier may not see the maker's stake), Fig 2 (provenance is not right),
Fig 9 (a null at a link is a block). No score claim.
