WATSON 197 — Q2 library-fit memoization pre-registration (WATSON 196 outcome branch)

STUCK AT: the per-slot library-fit walk inside route() — slowest pilot turn
lookup_unit/library_fit nested chain 192.252s over 4314 calls (96.4% of
ROUTE scope, WATSON 196). _library_fit already characterises the gap and
ranks candidates (tether.py:19041); the cost is repeated full fits.

RESIDUAL (effect, per slow turn): repeated _library_fit evaluations for
routed slots whose fit inputs (slot, exclude, fit key, library contents)
have not changed since an earlier lookup this step — the same invariance
_fit_tier0 already exploits for stored None fits (tether.py:19011-19039).
ROUTE: broken-mechanism at the habitat seam; INWARD — memoize _library_fit
results per (slot, exclude, _fit_key, library identity) for the step's
duration at the route() call seam; no ranking change, no exclusion change
(a memo hit returns exactly the unmemoized result by construction).
MINT: phi_fitmemo = per-step memo dict consulted in _lookup_unit before
_fit_counted, stamped with the library's identity at first fill.
Guards (product): SUPPORT — 192.252s/4314 calls measured real;
REACHABILITY — composes from held _fit_key machinery only; NOVELTY — no
per-step fit memo exists (tier0 caches only None verdicts across steps).
DECIDES: (a) synthetic equivalence — full test suite green with memo on,
and a targeted test where a repeated same-key lookup returns the identical
term with the underlying fit evaluated once; (b) live pilot lookup_unit
seconds on the slowest turn drop >=50% vs the WATSON 196 pilot (192.252s)
with the same keys chosen (ledger reasons unchanged in shape). Either
failing refutes: any different fit chosen anywhere, or pilot lookup seconds
not halved. Panel precondition: live Game, 60s episode, single-flight vs
contact runs, WATSON 188-196 instruments in variant (pilot log carries both
old and new seconds for the comparison, memo-hit counters named).
TREATMENT-EXECUTED: memo hit/miss counters printed per turn; a pilot whose
slow turn never repeats a key is panel-incapable for clause (b), reported
as such, not a pass.
EXECUTES CHECK at implementation: miss path calls _fit_counted exactly as
today (counted on synthetic step vs routed-slot population).
REFUTER: as in DECIDES. Adoption needs (a) AND (b); the 30-turn WATSON 180
gate remains the later Q2-room settle, not this change's.
Goal slot: plumbing-freedom (+ library-leverage: the walk is the library
being asked per slot; cheaper asks = more composition per budget).
