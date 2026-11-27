WATSON 81 — trace inference: the signal is real; the descriptions were malformed (2026-11-25)

After WATSON 80 fixed chunk granularity, the extractor found REAL cross-game structural invariants:
`moved=4|resized=2` on 7 games (31 chunks), `moved=3|resized=2` on 7, `moved=1|resized=2|ut=y`
on 6 -- reproducing the independent WATSON 66 finding. So the human-trace signal exists and is
findable at chunk granularity. But every one reported `findable=False` against composer.lookup.

DIAGNOSIS (diag_lookup_desc.py, this turn): that was MY descriptor's fault, not the architecture's.
composer.lookup lights a junction only when TWO readings of the same type are described:
  {'o0.col':'POSITION','o1.col':'POSITION'} -> 18 pairs
  {'o0.row':'POSITION'} -> 0 pairs, {'o0.colour':'COLOUR'} -> 0, {'cell.delta':'DELTA'} -> 0
My _describe emitted one invented reading per effect type (cell.delta, cell.colour), so it could
never light a junction. The gridworld observation's real types are EXTENT (o0.row/col/colour/shape),
and a moved/resized effect is naturally a pair of such readings.

SEQUENCE OF PRECONDITION FAILURES CAUGHT IN THIS EXTRACTOR (recorded, not hidden):
1. frame granularity -> only own clocks (~1 cell/frame); fixed to chunk granularity (WATSON 80).
2. exact-colour signature -> no cross-game recurrence (ARC recolours); fixed to the answer key's
   structural signature (moved/resized/recoloured/...).
3. malformed reading names (cell.delta) -> lookup lights nothing; real readings are o0.col etc.
4. single reading per type -> lookup needs two readings of a type to light a junction.

VERDICT: the derivation and the data are sound; the extractor's description stage (W79) was
malformed in three successive ways. The fix is to emit pairs of real same-typed slot readings,
which is exactly composer.lookup's contract. This is a wiring correction, not a capability claim.

STOP RULE HONOURED: four silent/caught preconditions in one session is the corpus's signal to
reassess rather than keep patching. The next step is NOT to patch again immediately. It is to state
the corrected contract (pairs of same-typed real readings) and verify it produces findable
descriptions on ONE signature before touching the extractor further -- one change, measured.

No agent decision changed; trace_infer.py is read-only and untracked on development.
FIGURE CENSUS: Fig 5 · Fig 9 (verbatim). Strained: none.
Anchor: diag_lookup_desc.py (18 pairs for two POSITION readings); WATSON 80 invariants (7-game
moved=4/resized=2); WATSON 66 independent finding.
