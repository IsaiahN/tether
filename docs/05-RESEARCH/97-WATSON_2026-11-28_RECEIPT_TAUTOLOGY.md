WATSON 97 — why the first GARC score was 0.007: a credit check that could never fire

GROUND (read from the actual kernel output, 73 receipts, fetched with
`kaggle kernels output ... --file-pattern garc_receipts`):
  game 2 only · 73 rows · key Space on all 73 · `credited: false` on all 73 ·
  on every row `moved == baseline` exactly (e.g. c1 39859/39859, c2 647/647, c3 1652/1652).
  Total moved 579559, total baseline 579559, credits 0.

CAUSE (write site `kaggle/gga_adapter.py::step`): the baseline and the effect were computed from
the SAME frame pair. At the top of the step the code set
`self._base = sum(regions(self.prev, cur))` -- the current interval -- and then closed the previous
bet with `_read_effect(self.last["before"], cur)`, whose baseline read is that same `self._base`.
The same two frames produce both numbers, so `moved > base + 8` is false by construction. The
affordance table never gained a hit, every key stayed untried, and the agent picked the first one
forever. This is the corpus's named failure inverted: a check that cannot disagree with you is not
evidence; here it was a check that could never AGREE, so no learning was possible.

DERIVATION (figures, before the fix):
  - Fig 5 :830-833 "The acceptance test is a bargain, not a threshold... A term that explains
    everything by saying nothing fails this" -> a credit signal computed from its own input is
    not a price paid by the ground.
  - Fig 11 :328 "An improvement that does not change contact changes nothing" -> with no credit,
    the affordance never changed contact on any game.
  - Fig 2 :260 "Provenance shows a ruling was reached legitimately. It never shows it was right:
    the ground does that" -> the 73 receipts are honest provenance of an agent that never learned.
  - Fig 1 "residual R indexed by object slot" -> the comparison must be between the motion BEFORE
    the bet and the motion AFTER it, per slot, not the same interval twice.
  Verdict: TRIANGULATED (Fig 5 + Fig 11 + Fig 1), no world source needed.

FIX (L1): baseline = motion measured in the PREVIOUS interval, captured BEFORE overwriting it;
effect = motion in the interval in which our action was held. Credit iff effect > baseline + 8.
The two numbers now come from different frame pairs, so the check can fail and can pass.

WHAT THE RECEIPTS DO NOT YET SAY: only game 2's rows were in the file; a game with zero receipts
is ambiguous (never acted, or receipts flushed only from the last game's copy). Do not conclude
per-game contact failure from this file alone. The fix is about the check, which is refutable in a
unit test without any game.

ANCHOR: C:\TETHER_RUNS\KAGGLE_GGA\receipts\garc_receipts.jsonl (73 rows); ground score 0.007,
rank 583/603 (WATSON 96).
