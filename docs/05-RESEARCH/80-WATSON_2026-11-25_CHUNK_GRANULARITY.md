WATSON 80 — the missing signal was chunk granularity, not absent data (2026-11-25)

RESIDUAL: the human-trace extractor asked which slot readings change on each frame transition and
found only the agent's own clocks (age, stability), with ~1 board cell changing per frame. I was
about to report a precondition failure ("no human-effect signal to infer from"). Isaiah corrected
the framing: "that would be a chunk size issue right?" -- a walkthrough chunk is a meaningful unit
("get item X before dungeon Y"), not a single avatar step.

MEASUREMENT (diag_chunk_effect.py, read-only, this turn): reverse_engineer.chunk_replay groups the
replay into chunks of median 8 frames. Board change from a chunk's FIRST to LAST frame:
- cd82: 18 chunks, 17/18 with a board change, median 325 changed cells
- ar25: 73 chunks, 73/73, median 440
- r11l: 24 chunks, 23/24, median 158
So at frame granularity there is ~1 cell and only clock slots; at chunk granularity there is a large
real board change in nearly every chunk. The signal exists; I was sampling below its resolution.

FIGURES (verbatim, verified in WATSONs 75-79):
- Fig 1: "The gap is measured per object, not per step. A system that averages across objects has
  thrown away the only signal that says where to look." -> per-step measurement is the named error.
- Fig 7: "room t / room t+1 / room t+2" -- the room chain is the unit of change, not the frame.
- Fig 9: "describe it before you go looking" -- the description must be at the unit the question is
  about (the chunk), not a finer unit that only shows the avatar's own motion.
- Fig 5: "mint phi if the description length pays" -- a one-cell clock change cannot pay; a 158-440
  cell arrangement can.

VERDICT: the extractor must describe each CHUNK as one incident (start frame -> end frame), not each
frame. D1's invariant core then runs over chunk incidents across games; D3's causal unit groups the
changed slots of a chunk by source_of at the boundary; D2's credit stays with the agent's mint/ground.
This also resolves WATSON 77's HUD worry without a row band: a one-cell score tick within a chunk
is negligible against 158-440 changed cells, so it cannot define the incident.

CORRECTION to WATSONs 75/77: "no human-effect signal" was wrong -- it was a sampling-resolution
error. Kept as the record of what the frame-level probe saw.

FIGURE CENSUS: Fig 1 · Fig 5 · Fig 7 · Fig 9 (verbatim). Strained: none.
Anchor: diag_chunk_effect.py measured on cd82/ar25/r11l; reverse_engineer.chunk_replay.
