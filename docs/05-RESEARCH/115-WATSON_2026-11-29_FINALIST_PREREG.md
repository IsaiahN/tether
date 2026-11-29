WATSON 115 — pre-registered finalist selection (before any second score)

Rule 2 of the official competition rules allows up to two Final Submissions for judging. Five
variants are queued (v4 credit, v5 ledger, v6 refusal, v7 click start, v8 brief parser); only two
can be judged. Fixed now, before reading their scores:

  1. Rank every SCORED variant by public score, descending.
  2. Select the top two. Ties break by earlier submission ref (a deterministic, pre-result rule).
  3. A PENDING or unsubmitted variant cannot be selected, however promising its source reasoning.
  4. Do not select by how many fixes a variant carries, or by our preference among mechanisms.

REFUTER for the current hypothesis stack (WATSONs 97/104/108/111): if the highest scored variant
among v4-v8 is still within noise of 0.007, the source-derived fixes did not change the ground;
the explanation of the near-idle score is then elsewhere, and no further patch should be stacked
from these hypotheses alone.

Recorded before the scores land so the choice cannot be tuned after seeing them.
