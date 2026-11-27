WATSON 91 — a whitebox method for the chunking transfer claim (2026-11-27)

QUESTION (effect terms): what method could demonstrate, or honestly refuse, the claim that a
composition learned while watching humans on game A transfers to an unseen game B? Each option:
(a) count carried rows/terms -- a frame-internal number, and the exact proxy that has failed here
    before (WATSON 83); (b) compare aggregate scores across games -- pooling, forbidden; (c) trace
    one carried method through a chain of ledger receipts and let B's ground vote. The question is
    which of these can be refuted rather than merely confirmed.

DOMAIN CENSUS (before any figure line chosen):
  R: arity 1 (one handoff) · symmetry broken (A trains, B votes) · scale 1800 cycles, one seed.
  - training domain (A): actors human replay / agent / routine; currency = ground-paid settlement;
    anchor = `routine_end outcome=done` with emitted acts > 0.
  - membrane domain: actors = kind-form / lineage / standing; currency = provenance; anchor =
    `routines_by_kind` row naming A, cycle and form.
  - transfer domain (B): actors = carried form / slots / interface; currency = contact; anchor =
    `routine_bound` then `routine_end outcome=done` on B.
  - union: A's settlement ∩ B's run = one handoff, with its own loop (Fig 7).
  - order (Fig 3): A settles → membrane carries → B binds → B runs → ground votes. A null at
    link k forbids any conclusion past k.

TETHER (primary, verbatim; lines from a fresh extraction of figures/*.svg -- `docs/FIGURES_TEXT.md`
is absent on this branch, so the numbering is the extract's, not the canonical doc's):
  - Fig 4 :759-760 "carry up / a method that can be reapplied / verified, and compressed to its
    essentials" -> the carried object is a VERIFIED method, not an observed sequence.
  - Fig 4 :773-775 "Only methods cross up. Only head starts come down... Never the recording of a
    particular success." -> a carried kind-form may enter B, but a recording of A's actions may not.
  - Fig 4 :781 "So take the round trip and measure the gap." -> the gap after carry is itself a
    required reading, not a nuisance to hide.
  - Fig 5 :858 "A term is settled when the ground pays for it. A term is usable when something can
    compose over it. Those are two conditions and this figure names one." -> settlement in A and
    usability in B are TWO receipts; neither implies the other.
  - Fig 7 :951 "A room's agreement is variation, not a verdict. Selection between rooms is where
    the ground votes." -> A's own routine counts cannot certify transfer; B's ground must.
  - Fig 7 :953-955 "Progress per handoff has two factors. Zero either and the chain runs in place:
    the bracket's fidelity across the handoff / the ground's pressure on the room" -> both the
    kind-form's fidelity and B's ground pressure must be measured, not assumed.
  - Fig 11 :328 "An improvement that does not change contact changes nothing" -> the carried form
    must be BOUND and RUN on B; presence in a library is not contact.
  - Fig 9 :1057 "narrowing gets you close, the ground decides"; :1059 "Only a sealed room can be
    searched to the end... searching and finding nothing proves nothing" -> a null at an early
    link is a BLOCK, not a finding about transfer.
  - Fig 2 :260-261 "Provenance shows a ruling was reached legitimately. It never shows it was
    right: the ground does that" -> lineage records are necessary but never sufficient.
  Verdict: TRIANGULATED (Fig 4 + Fig 5 + Fig 7 + Fig 11, low overlap) -- transfer is a receipt chain
  terminating in B's ground, with a round-trip gap reported.

WORLD (secondary corroboration; both sources read):
  - comparative cognition: Torsell & Barrett, Synthese 203:209 (2024), "Learning how to learn by
    self-tuning reinforcement", §3: "Harlow found that the monkeys initially learned to select the
    right object within a problem by means of a process that is closely modeled by simple
    reinforcement learning. But in later problems, the monkeys learned where the food was much
    faster and in a qualitatively different way." Harlow's 1949 design ran 344 *new* problems and
    measured trial-2 success on each. PREDICTS: transfer is shown on NEW instances, by a change
    in the rate of learning, never by replaying a trained instance. Corroborates Figs 4/7.
    URL: https://link.springer.com/article/10.1007/s11229-024-04649-1
  - cognitive skill: Singley & Anderson, *The Transfer of Cognitive Skill*, Harvard UP 1989
    (publisher page read): "One skill will transfer to another, they argue, to the extent that it
    involves the same productions or the same declarative precursors... transfer can be localized
    to specific components". PREDICTS: measure transfer at the shared METHOD COMPONENT, not at a
    whole board's score; partial transfer is expected and must be localised. Corroborates Fig 4's
    compressed method and Fig 7's fidelity factor.
    URL: https://www.hup.harvard.edu/books/9780674903401
  Neither source overrules a figure; both predict exactly the receipt-chain shape above. A noted
  limit from Harlow/Warren 1952 and Medin 1972 (transfer between learning sets is "by no means
  complete or perfect") matches Fig 4's round-trip gap: do not expect the carried form to land
  unchanged.

METHOD (the deliverable of this WATSON; three lines of agent code at most):
  0. PRE-REGISTER, before any run: the unit is one settled kind-form (not a routine's object-bound
     render); the ground reading is `rlvr._rate` on B's components vs the stated null ceiling;
     A = a named replay game, B = a different named game, seed fixed, cycles > the largest
     outstanding routine budget observed in A's ledger (measured: 968 on cd82; 1800 is a window
     that exceeds it, and is already a project proving-ledger length -- NOT a fitted constant).
  1. A SETTLED: run A; require a `routine_end` with outcome DONE, emitted acts > 0, and a
     `routines_by_kind` row carrying A's name and cycle. If absent, STOP and name the block.
     Current state blocks here (WATSON 90: an actuator routine with budget 968 and 0 acts holds
     the slot), so the first application will honestly return a block, not a null.
  2. CARRIED: lineage write in A, load in B; require `routines_in > 0` and, per level in B,
     `routine_bound > 0` with the bound form's key. If bind is zero, STOP and name the strict bind
     precondition (exactly one slot/object of that kind) as the block.
  3. B RAN: add ONE whitebox marker at the adoption write site -- the `routine` row records
     `source=carried:<key>` when the winner came from `_carried_cands`; require the matching
     `routine_end outcome=done` with emitted acts > 0 under the same plan id. Without the marker,
     presence and use are indistinguishable, which is the Fig 4 recording/import confusion again.
  4. GROUND VOTES: compare B's `rlvr._rate` with carried vs no-carried arm, same seed, per game,
     never pooled; report the round-trip gap (A's form as written vs B's form as bound) beside it.
  5. CLAIM ONLY IF links 1-4 all have matching ids. Otherwise report the FIRST missing link and no
     conclusion past it. Every link is a ledger row that could have been refuted and was not.

VERDICT (from the figures): this is the method; it is whitebox because each stage is an explicit
receipt with a denominator and an id, and transparent because a reader can replay the chain from
A's ledger to B's ground without trusting an internal count. The current "not demonstrated" status
stays true until link 4 votes.
  cost if wrong: a carried form appears to transfer because B's ground moved for another reason
  -- prevented by the paired no-carried arm and by requiring the matching plan id;
  undoable: yes -- the only agent change is a ledger marker behind an arm, OFF byte-identical;
  reversed by: a run in which all four links carry matching ids and the ground reading is absent,
  or a carried form that binds and runs on B with no `source=carried` row (the marker lying).

FIGURE CENSUS: Fig 3 (order) · Fig 4 (methods cross, round trip) · Fig 5 (settled ≠ usable) ·
Fig 7 (handoff factors, ground votes) · Fig 9 (null is a block) · Fig 11 (contact) · Fig 2
(provenance ≠ right). Strained: none.

Sources: [Torsell & Barrett 2024](https://link.springer.com/article/10.1007/s11229-024-04649-1);
[Singley & Anderson 1989](https://www.hup.harvard.edu/books/9780674903401).
