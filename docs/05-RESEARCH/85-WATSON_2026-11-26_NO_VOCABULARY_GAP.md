WATSON 85 — withdrawal: there is NO count-vocabulary gap (2026-11-26)

WATSON 84 concluded the human-trace route was blocked at the description stage by a vocabulary
gap: "resize 0, many 0, vanish 0" in the library. That conclusion is WITHDRAWN. I measured the
wrong vocabulary twice -- the A6i collision the corpus names (two things called "vocabulary").

MEASUREMENTS (this turn, each correcting the last):
- probe_vocab_structure.py measured given.json (the LANGUAGE/concept library): resize 0, many 0.
  Wrong vocabulary -- composer.lookup does not search concept names.
- verify_count_atoms.py / a live Gamma measured the DEFAULT gridworld atom set (13 atoms):
  idn/inc/dec/dbl/neg/wrap/take/same/other/above/all/any; no count atoms. Also the wrong set --
  that is the toy world, not the ARC path.
- verify_count_atoms2.py measured the ARC atom set (arc_atoms.three_spaces(arc_predict.predict()),
  84 atoms), which is what the ARC agent and the inference extractor actually use:
  count=True, count_true=True, size=True, add_n/rem_n/dcells/dh/dw/colour_changed=True,
  area/holes=True. ALL the count and delta readings exist.

VERDICT: there is no vocabulary gap. The agent can already say "N objects changed reading R" --
count, size, area, holes and the per-object deltas are atoms in its set. So WATSON 84's boundary
("blocked at description stage, vocabulary has verbs but no counts") is false, withdrawn, and kept
as the record of a wrong measurement. WATSON 83's other half stands: my _describe emitted 3 generic
same-typed readings and collapsed the invariant; THAT is a defect in my extractor, not the agent.

WHAT REMAINS: the extractor's description stage should emit descriptions over the REAL count atoms
(count/size/add_n/rem_n/dcells typed EXTENT/DELTA) rather than generic o0.col/o1.col pairs. Then
re-measure findability and whether offers change. No architectural blocker was found; the blocker
was my measurement error.

STOP RULE: three vocabulary misidentifications in one thread is the corpus's A6i failure ("check
what a name means in both places you are using it"). Before any further build, name which vocabulary
is meant, in every probe, and cite the write site. trace_infer.py uses the ARC atom set -- all
probes must use arc_atoms.three_spaces().

FIGURE CENSUS: Fig 5 · Fig 9 (verbatim). Strained: none.
Anchor: verify_count_atoms2.py (84 ARC atoms, all counts present); arc_atoms.py:1002/1213 count
atoms; WATSON 84 withdrawn; WATSON 83 description collapse.
