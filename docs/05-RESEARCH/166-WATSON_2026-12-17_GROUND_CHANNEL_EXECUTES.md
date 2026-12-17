WATSON 166 — the ground channel executes: the agent now starts the game and plays

PRECONDITION (WATSON 165, checked before the change): SumoOCR reads the off_line title screen at
confidence 0.99-1.0 ("press space to start", "Score: 0", every instruction line), 0.26-1.0 s a
frame, and the labelled counter changes within a run. Treatment-executed is reported below.

CHANGE (d6acdd8c, Focus: L1 screen-ground): `kaggle/gga_adapter.py` reads the screen's own words
every third step behind `TETHER_GARC_SCREEN_READ` (lazy sumoocr; abstains where absent). Labelled
counters (score/health/points/lives, never "Highscore" as score) ride every receipt; a generic
starter instruction ("press <key> to start/begin/play") is consumed by the pick while it stands,
three tries then set aside. Four RED-first tests in `tests/test_gga_adapter.py`; the notebook
ledger now carries score/health/starter. No game id, no goal, no counter direction is bound:
the reading is perception, the press is still verified by its own frame change.

MEASURED, work_20261216_181543 (dataset rebuilt from d6acdd8c) vs work_20261216_120000 (before):
  turns/presses        72 / 49        (was 99 / 74 -- OCR latency costs decisions, stated)
  Space tried/credited 6 / 2          (was 1 / 0; opens the run Space,Space,Space)
  ArrowUp               34 / 20       (was 10 / 1)
  last credited turn    69            (was 21; residual no longer collapses to a dead zero-run)
  labelled score rows   8 of 72, max counter 53    (title-phase readings; in play the HUD shows
                                                    a bare number, which parse_counters does not take)
  methods carry         activate 22 tried / 2 moved (was 15 / 0), arrow 1211 / 137
  recording             at 45 s the playfield: vehicle on the green line, score 34, blue square
                        adjacent, orange blocks elsewhere -- gameplay, not the title screen

REFUTER (165): not met -- the per-key table changed with the reading live. That satisfies the
precondition for the NEXT question; it is not a capability claim. Steering credit is still
pixel-motion against the previous interval, the counter is recorded but not yet consumed by the
ranking, and staying on the line as such is not learned. Score 53 against the game's reference
781 says the same thing without ornament.

LIMITS, stated: (a) on Kaggle sumoocr is absent, so the daily retest abstains -- byte-identical
path -- until the wheel/models are vendored into the dataset; (b) turns fell 99 -> 72, the price
of reading every third frame; (c) `GARCWorld` (the tether.Agent habitat) does not carry this slot
yet -- the live path is still the adapter, and the slot must migrate when the notebook does.

NEXT L1 CANDIDATE (not stacked): consume the in-play counter -- score delta and health while the
starter text is absent -- in the ranking, after a bare-number HUD reading exists. v12 (ref
59980052) was still PENDING at 2026-12-17T00:12Z; no number from it is attributed to anything.
