WATSON 83 — what "104/104 findable" actually meant (2026-11-25)

WATSON 82 reported the trace-inference precondition passed: 104 cross-game structural incidents,
104/104 findable by composer.lookup. Before wiring that into the agent (the focus seat had refused
further L2 commits, pressing for an L1 change), I measured what the offers really were.

MEASUREMENT (test_prior_reach2.py, this turn):
  distinct descriptions across all 104 incidents: 3
  agent-own (one EXTENT pair): 34 offers
  union of all prior offers: 102; beyond agent-own: 68; zero-offer descriptions: 0
So the 104 incidents collapse to THREE descriptions: _describe maps every structural signature to
one of extent/col/(colour|shape), and all gridworld readings are typed EXTENT. The count that makes
an invariant meaningful -- moved=4, resized=2 -- is not in the description at all; it was collapsed
before lookup. "104/104 findable" was 3 shapes repeated, a proxy whose denominator hid the content.

The +68 offers are real but come from three generic reading names lighting more junctions, not from
the agent learning the cross-game structure. Wiring that in would be width, not inference -- exactly
the "widening that adds readings without moving reach" that INDEX:36134 records as inert.

DECISION: do NOT wire the L1 change to clear the focus seat's STALL. A correctly-computed number
that means less than it appears is the failure mode CLAUDE.md names ("a proxy is a number pretending
to be a shape"); clearing a seat with it would be worse than holding. The STALL is not a licence to
manufacture an L1 change.

THE REAL GAP this exposes: composer.lookup's input is {reading: type}; it has no place for the
structural COUNTS that carry the invariant. So either (a) the invariant must be expressed in a
vocabulary that DOES encode structure (given.json COMPOSITE entries, ATTRIBUTE_INDEX clusters,
relations.json -- WATSON 79's substrate), or (b) these invariants cannot enter search at all and
the human-trace route to library composition is blocked at the description stage. Which one is an
empirical question about the library vocabulary, not a design choice -- check before building.

CORRECTION to WATSON 82: "precondition passed" overstated it. The descriptions are findable, but
they do not carry the invariant. Kept as the record of what the number saw.

FIGURE CENSUS: Fig 1 · Fig 5 · Fig 9 (verbatim). Strained: none.
Anchor: test_prior_reach2.py (3 descriptions, 102 offers); INDEX:36134 inert widenings.
No code changed; focus seat STALL remains 5, deliberately not cleared with a manufactured L1.
