WATSON 203 — Q2 per-candidate left repeat census pre-registration

STUCK AT: 4314 distinct fits on the slow turn, lookup_unit 209.101s
(WATSON 201) after fit-memo (WATSON 197, 0 hits) and pool-cap (WATSON 201,
0 cuts) were refuted/inert. `retrieval.retrieve` already orders by gap fit
(retrieval.py:181-244), so this is not a registry walk; the residual is
_cl_left(cand, slot, hist, cells) work across candidates and fits.

RESIDUAL (effect, per slow turn): _cl_left calls keyed by (candidate name,
slot, history epoch) across the turn — how many are repeats of an earlier
identical call, i.e. a share that a memo could remove if present.
ROUTE: broken-mechanism at the habitat seam; INWARD — measure the held
_cl_left seam from the pilot variant (wrap Agent._cl_left with a counters
dict; no core change, no knob change), on the guaranteed slow-turn panel
NB_TRAIN_S=300, single-flight vs contact runs.
MINT: phi_clcensus = per-turn {total calls, distinct (cand,slot,histlen)
keys, repeat share, seconds} printed with turn_dt/site timers. Guards:
SUPPORT — 209.101s measured; REACHABILITY — held _cl_left seam only;
NOVELTY — no per-candidate-left census exists. Consumer named: pilot print
+ this record; nothing in the agent reads the counters.
DECIDES: if the guaranteed slow turn shows >=50% repeated _cl_left calls
with a stable (cand,slot,histlen) key AND the repeats cost >=50% of
_cl_left seconds -> next design pre-registers a per-candidate-left memo
(different key from WATSON 197's fit memo, which had 0 hits). Else bank
diffuse-cost verdict and the next room is line-grain sampling inside
_cl_left itself. Refuter: panel <3 turns with no >60s slow turn (one
NB_TRAIN_S=600 retry, then panel-incapable banked), or census missing on
the slow turn. No capability claim settled by this census.
PANEL PRECONDITION: NB_TRAIN_S=300 guaranteed panel (WATSON 201 produced
a 312.51s close), single-flight, existing timers in variant.
EXECUTES CHECK: wrapper counts every _cl_left call on a synthetic step vs
the number of candidates judged that fit (same-site population).
Goal slot: plumbing-freedom (+ library-leverage).

OUTCOME (this commit): DIFFUSE branch banked — DECIDES clause failed, and
the census relocated the cost. Guaranteed pilot work_unified_20261219_182230
(NB_TRAIN_S=300, single-flight held; first attempt 182118 failed at the
notebook wrapper print, seat-script fix only — no core change): slow turn
occurred (turn3 close 303.36s, lookup_unit 4314 calls/203.63s). Census on
that turn: _cl_left calls 4314, distinct keys (cand,slot,histlen) 4314,
repeats 0, repeat seconds 0, TOTAL _cl_left seconds 0.204 — i.e. ~0.05%
of lookup seconds. DECIDES required >=50% repeats AND >=50% of _cl_left
seconds in repeats: both refuted. No per-candidate-left memo warranted.
Reading: _cl_left is cheap; the 203s inside lookup_unit sits elsewhere in
_library_fit's judge path — candidate rebindings, guard/residual
observation, _bits, and best-bound comparisons (tether.py:19209-19224),
with the earlier pool-cap work showing 4314 distinct fits and ledger
records ruled out (WATSON 196/201). Next room: per-sub-site timers inside
_library_fit (_rebindings, _guards/_residual_obs, _bits, _cl_left-check)
on the same guaranteed panel. Seat-script variant retains census wrapper;
repo tree unchanged by this measurement.
