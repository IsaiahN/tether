WATSON 207 — Q2 line-grain stack sampling pre-registration

STUCK AT: lookup_unit ~250s on the guaranteed slow turn, 4314 fits. Every
named method sub-site was ruled out (_cl_left 0.25s, _residual_obs 0.23s,
_guards 0.08s, ledger 0.64s — WATSON 203/204), module wrappers for _bits and
_rebindings never fired, and the key_of memo (WATSON 205) refuted on ground.
The cost is in code reached by inline calls or module-level functions that
method wrappers cannot see.

RESIDUAL (effect, per slow turn): stack-sample counts keyed by
(filename, lineno, function) for frames in tether.py / retrieval.py during
the close phase — a line-grain census of where the 250s actually sits.
ROUTE: broken-mechanism at the habitat seam; INWARD — sample the pilot's
main-thread stack every 20ms during each turn (existing _Sampler in the
variant, no core change, no knob change) and tally ALL frames, not a manual
group classifier. Guarantees: same NB_TRAIN_S=300 panel, single-flight.
MINT: phi_linesample = per-turn top-15 frames {file:line:func: samples}
printed with turn_dt; total samples must bracket close seconds at 20ms
cadence (±25%). Guards: SUPPORT — 250s measured; REACHABILITY — observer
only, nothing in the agent reads samples; NOVELTY — no line-grain census
exists.
DECIDES: if the slowest turn has one frame holding >=50% of samples, next
design pre-reg targets that line. Else bank diffuse verdict: the residual
is spread across the candidate loop, and the next room is a structural
change (cap the fit count with an owed continuation per candidate rather
than per fit), pre-registered separately. Refuter: no >60s turn after one
NB_TRAIN_S=600 retry, or sampler missing on the slow turn. No capability
claim settled by sampling.
PANEL PRECONDITION: WATSON 201/203/204/205 panels produced 303-378s closes.
EXECUTES CHECK: sample count on a synthetic 1s step vs 50 expected at 20ms.
Goal slot: plumbing-freedom (+ library-leverage).
