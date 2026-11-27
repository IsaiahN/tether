WATSON 84 — the human-trace route is blocked at the description stage (2026-11-25)

DECISIVE MEASUREMENT (probe_vocab_structure.py, this turn): the library vocabulary carries the
verbs but not the counts that make a structural invariant meaningful.
  translate -> 2 (human|translate, agent|translate); recolour -> 2; removed -> 4; count -> 19
  resize -> 0; resized -> 0; many -> 0; vanish -> 0
So no entry can express "moved=4 AND resized=2". The 104 invariants found by trace_infer are real
and cross-game, but composer.lookup's input ({reading: type}) and the library's kind vocabulary
cannot carry their structural content. WATSON 83's empirical question is answered: option (b).

THE CHAIN, MEASURED END TO END:
  chunk unit (W80) -- PASS (158-440 cells/chunk)
  structural signature from answer key -- PASS (colour-independent, 7-game invariants)
  invariant core across games -- PASS (104 incidents, WATSON 66 reproduced)
  DESCRIPTION into search -- BLOCKED (3 generic shapes; vocabulary has no count structure)
  agent mint/ground credit -- not reached

VERDICT: the human-trace route to library composition is blocked at the description stage, and the
block is a vocabulary gap, not a wiring gap. There is nothing to wire behind an arm that would
change what the agent can reach -- adding the three generic offers would be an inert widening
(INDEX:36134), which is why I did not manufacture that L1 change to clear the focus seat's STALL.

WHAT WOULD UNBLOCK IT (figure-faithful options, not rulings):
- a count/structure instrument: atom(s) for "N objects changed reading R" so the invariant shape is
  sayable. Fig 6: an instrument is extended from a worse reading already returning something -- the
  answer key's per-chunk counts ARE such a reading, currently unused by the agent path.
- or the agent derives the count itself from framepair/observer deltas (which already report
  dh/dw/dcells/add_n) and mints a term over those -- the counts exist in the agent's own sensors;
  they are not in the library vocabulary because nothing has named them as terms.
This is a real next build (a means, not an answer): the counts are already computed by arc_percept
and the observer; naming them as atoms would let the agent say the invariant it can already see.

STOP CONDITION: the focus seat STALL is 5 and will refuse further L2/L3 commits. The next commit
must be the L1 that names those count readings as atoms -- which is exactly the build that unblocks
the chain. That is the honest L1, not a manufactured one.

FIGURE CENSUS: Fig 1 · Fig 5 · Fig 6 · Fig 9 (verbatim). Strained: none.
Anchor: probe_vocab_structure.py (resize/many/vanish 0; translate/recolour/count present);
trace_infer.py 104 invariants; WATSON 83 description collapse; INDEX:36134.
