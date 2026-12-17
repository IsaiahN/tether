WATSON 172 — improvement queue opened; Q1: the red word-map gate

The pipeline improvement queue loop (aut_2853a84a0001hQHSo1rKGiUQ85, replacing
aut_28429e124001GKy5B4IwDYhevb) works this queue top-down, one change per tick, each behind
its own pre-registration (Q1 excepted below: its refuter is the already-red test):
  Q1 red word-map gate        Q4 variance source (measurement only)
  Q2 unified starter          Q5 retest vendor attach
  Q3 rise attribution         Q6 history cleanup scope

STUCK AT: step 1 of every retest slot -- full pytest is red, so slots stop before any
dataset/kernel/submission (09:00 slot 2026-12-17 stopped exactly there).

PERCEIVE (per slot): tests/test_word_map.py W0 fails: "an agent module reads the word map:
brief_read.py". READERS_RECORD_ONLY = (affordance.py, tether.py), last touched 2026-11-16;
brief_read.py has read library/word_map.json by design since 2026-12-14 (3df7b78e).
Proven pre-existing at eb3c0e43 (parent of the unified slice) by git show: same allowlist,
same brief_read read. Not introduced by any 2026-12-17 agent change.
ROUTE: broken-rebinding of the exemption data -- the reader is admitted in substance
(record-only, below) but not listed. Exemptions are data, not logic: the fix is the list.

RECORD-ONLY EVIDENCE (brief_read.py, read at its write sites):
  - opens word_map.json / relations.json / vocabulary.json read-only (lines 40-44); the
    only `open(` calls in the file are those three reads;
  - no gamma/standing/promote/write reference besides its own docstring: "nothing writes
    standing: this produces candidate intentions for the ordinary bet" (line 10);
  - returns rows / intentions / sentence model dicts; chooses nothing;
  - sole importer in the repo is tests/test_ocr_read.py -- not on any live decision path.

DECIDES: if adding "brief_read.py" to READERS_RECORD_ONLY (with this justification in the
comment) makes test_word_map pass AND the full suite is otherwise green -> adopt, Q1 DONE.
If the suite is red elsewhere, or brief_read is found to write/choose anywhere -> bank it,
widen nothing further.
REFUTER: test_word_map still fails after the addition, or any OTHER test fails in the full
run -- either stops the adoption (revert), because a gate widened past a second failure is
the gate being moved, not fixed.
TREATMENT-EXECUTED: full `pytest tests -q` green count reported; ruff clean. No local game
run is named for a test-gate change: the panel is the test suite itself, and a game run
cannot show an allowlist. (Stated plainly so the absence is a decision, not an omission.)

OUTCOME (2026-12-17, main session on the user's queue instruction): DECIDES pass.
"brief_read.py" added to READERS_RECORD_ONLY with the justification above; test_word_map
OK (W0-W7, MF, MF6, byte-identical rebuild); FULL suite green (pytest dots to 100%, the
word-map failure was the only red); ruff clean after wrapping the allowlist line.
Q1 DONE. Retest slots no longer stop at step 1 on this gate; Q5 (vendor attach) is the
next queued item that changes what a slot actually executes on Kaggle.
