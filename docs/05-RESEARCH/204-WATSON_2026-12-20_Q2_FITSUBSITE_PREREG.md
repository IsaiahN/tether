WATSON 204 — Q2 _library_fit sub-site timing pre-registration

STUCK AT: lookup_unit 203.63s on the guaranteed slow turn with 4314 fits;
_cl_left ruled out (4314 calls, 0 repeats, 0.204s total — WATSON 203),
fit-memo refuted (0 hits — WATSON 197), pool-cap inert (0 cuts — WATSON 201),
ledger records ruled out (62557 calls/0.56s — WATSON 196). The residual
sits elsewhere in _library_fit's judge path (tether.py:19041-19414).

RESIDUAL (effect, per slow turn): seconds by sub-site inside _library_fit —
_rebindings (tether.py:18533), _residual_obs (21526), _guards (27678),
_bits (14036), characterise/retrieve, and the judge loop's own remainder —
keyed per call with counts, on the guaranteed slow turn.
ROUTE: broken-mechanism at the habitat seam; INWARD — time the held
sub-site methods from the pilot variant (wrappers on Agent._rebindings,
_residual_obs, _guards, _bits; retrieval.characterise/retrieve if exposed),
no core change, no knob change, NB_TRAIN_S=300 guaranteed panel, single-flight.
MINT: phi_fitsubsite = per-turn {site: [calls, seconds]} printed with
turn_dt/site timers. Guards: SUPPORT — 203.63s measured; REACHABILITY —
held method seams only; NOVELTY — no per-sub-site fit timing exists.
Consumer named: pilot print + this record; nothing in the agent reads them.
DECIDES: if the slow turn names one sub-site >=50% of lookup_unit seconds,
next design pre-reg targets that sub-site; else bank diffuse verdict and
next room is line-grain sampling inside _library_fit's judge loop.
Refuter: panel <3 turns with no >60s close (one NB_TRAIN_S=600 retry, then
panel-incapable banked), or timers missing on the slow turn. No capability
claim settled by timing.
PANEL PRECONDITION: WATSON 201/203 guaranteed panel produced 303-312s
closes; existing variant timers/census wrappers print per turn.
EXECUTES CHECK: wrapper counts per sub-site on a synthetic step vs calls
made by one fit (same-fit population; ratios reported).
Goal slot: plumbing-freedom (+ library-leverage).

OUTCOME (this commit): DIFFUSE branch banked — DECIDES failed; all named
sub-sites are cheap. Guaranteed pilot work_unified_20261219_195129
(NB_TRAIN_S=300, single-flight held): slow turn occurred (turn3 close
320.74s, lookup_unit 4314 calls/217.478s). fitsites on that turn:
_residual_obs 8628 calls/0.194s, _guards 4314/0.065s, _rebindings and
_bits never fired under their Agent-method wrappers (0 rows — they are
likely module-level functions or inlined, not Agent methods; wrapper
placement was wrong for those two, so their cost is UNMEASURED, not zero).
Named sub-sites total ~0.26s = 0.1% of lookup seconds: none reaches the
50% clause. clcensus again 4314 calls/0 repeats/0.212s. Next room: sample
stack frames inside _library_fit/_lookup_unit's candidate loop itself
(where the ~217s actually sits — inline judge logic, _may_bind/_head_accepts,
fits(), and candidate scoring), or fix wrapper placement for module-level
_bits/_rebindings first. Seat-script variant retains timers; repo tree
unchanged by this measurement.
