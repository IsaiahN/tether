WATSON 82 — trace inference precondition PASSED (2026-11-25)

After WATSON 81 corrected the description contract (two real same-typed readings, not one invented
reading), the chunk-granularity extractor was rerun across all 25 human replays.

MEASURED (trace_infer.py, read-only):
  structural incidents recurring in >= 2 games: 104
  findable by composer.lookup: 104/104
The top invariants (moved=4/resized=2 on 7 games, moved=3/resized=2 on 7, uniform-translate cases
on 6) reproduce the independent WATSON 66 finding. So the four-stage chain is verified end to end:
  chunk unit (W80) -> structural signature from the answer key (colour-independent)
  -> invariant core across games (D1) -> description as two same-typed readings (W79/D2 contract)
  -> composer.lookup finds a composition, which the agent's mint and ground still settle.

This is a PRECONDITION result, not a capability claim: the descriptions are findable, but no agent
decision has changed. The extractor is read-only and seat-side. The remaining build is to wire the
offered descriptions into the agent's normal lookup behind an arm, OFF byte-identical, with a
must-fail test and a per-game ground reading (does the offered composition move clears/reach).

FIGURE CENSUS: Fig 1 · Fig 5 · Fig 9 (verbatim). Strained: none.
Anchor: trace_infer.py measured 104/104 findable; WATSON 66 invariants; diag_lookup_desc.py.
