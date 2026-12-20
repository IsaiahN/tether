WATSON 205 — Q2 retrieval key-cache pre-registration

STUCK AT: lookup_unit ~217s on the guaranteed slow turn: 4,314 fits x the
whole library (~1,126 terms), where retrieval.retrieve calls key_of(term)
per term per fit (retrieval.py:181-244), and key_of sorts reads_ctx across
every atom of a term (retrieval.py:135-139). All sub-sites inside the
judge path were ruled out (WATSON 203/204: _cl_left 0.21s, _residual_obs
0.19s, _guards 0.065s, ledger 0.57s); the cost is the repeated free-key
computation across retrieve's one-pass library read.

RESIDUAL (effect, per slow turn): key_of evaluations per retrieve call x
seconds, against the population (library size x fit count) — a repeated
computation of a property declared at term construction.
ROUTE: broken-mechanism at the habitat seam; INWARD — memoize key_of by
(library identity, term name) inside retrieval, with cache invalidation
on library change; no ranking change, no exclusion, no closure stored.
MINT: phi_keycache = per-step dict {term: key} filled on first key_of use
and reused by retrieve/fits; all candidates still returned and scored.
Guards (product): SUPPORT — 217s/4,314 fits measured; REACHABILITY —
composes from held key_of/retrieve seams only; NOVELTY — no key cache
exists. Nothing is gated: key_of ranks, never excludes (retrieval.py:16).
DECIDES: (a) synthetic equivalence — full suite green with cache on, and
a targeted test where retrieve's returned order over an unchanged library
is byte-identical with cache on vs off; (b) live guaranteed panel
(NB_TRAIN_S=300, single-flight): lookup_unit seconds on slow turn drop
>=50% vs 192.252s WATSON 196 baseline with the same fit count and set.
Either failing refutes: any order change anywhere, or no halving.
PANEL PRECONDITION: WATSON 201/203/204 panels produced 303-321s closes;
existing variant timers print per turn.
TREATMENT-EXECUTED: per-turn lookup seconds + key cache hit/miss counters
printed by pilot variant.
EXECUTES CHECK at implementation: key_of calls on a synthetic step vs
library size x fits population (same-site ratio reported).
REFUTER: as in DECIDES. No capability claim settled by caching.
Goal slot: plumbing-freedom (+ library-leverage: same library, cheaper asks).

OUTCOME (this commit): REFUTED on clause (b). Clause (a) passed after one
real regression was found and repaired: id(term) alone as cache key let the
GC recycle ids and gave a stale key (test_world2d red: 5 vs 8 names; clean
tree was green), fixed by holding the term reference and checking identity;
suite then green and a targeted check showed byte-identical retrieve order
with hits/misses 2/2 across a library change. Live guaranteed panel
work_unified_20261219_213629 (NB_TRAIN_S=300, single-flight held): slow turn
occurred (close 377.95s), lookup_unit 4314 calls/250.244s — ROSE vs 192.252s
baseline, not halved. The memo cannot explain the cost: each of the 4314
fits sees a DIFFERENT gap (slot/hist/epoch), and key_of on library terms is
cheap relative to what dominates lookup_unit. Cache REVERTED unadopted;
tree clean at HEAD + this record. Next room: instrument the remaining
library_fit candidate loop by stack sampling at line grain (the judge's
inline _may_bind/_head_accepts/fits/best-bound path), not by method wrappers
that have already ruled out every named sub-site. Seat-script variant
retains wrappers; repo unchanged.
