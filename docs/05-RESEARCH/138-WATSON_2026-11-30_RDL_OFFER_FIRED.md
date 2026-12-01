WATSON 138 — RDL stage 1 landed; stage 2 is blocked upstream

MEASUREMENT (same instrument, same world, same arms as WATSON 137's precondition):
  BEFORE 12-cycle ls20, 8,426 rows: rdl_release 1 · rdl_offer 0 · rdl_settle 0 · rdl_refuse 0
  AFTER  12-cycle ls20, 8,554 rows: rdl_release 1 · rdl_offer 3 · rdl_settle 0 · rdl_refuse 0
The refuter in WATSON 137 said: if rdl_offer is still 0 after the change, withdraw. It is 3, so
the change reached the path. `conform/arms.py` A/B checks pass; the arms command's exit 1 is from
pre-existing raw-read BYPASS entries in `kaggle/`, not this arm. 3/3 new tests pass, including the
OFF arm restoring the old behaviour (0 rows) — the must-fail path, verified. Ruff clean.

WHAT CHANGED (L1): `tether.py:_rdl_offers` now records one `rdl_offer` per released preload whose
attached entry ENTERED the asked TOPK window; the old extra condition (an unattached entry with the
exact same base order) is retained OFF `TETHER_RDL_OFFER_ANY`. The row is a WITNESS: it still writes
no standing, no reach and no library change (WATSON 40's three quantities). Docstring and arms
registry updated at the write sites.

WHAT DID NOT CHANGE: `rdl_settle` and `rdl_refuse` are still 0. That is NOT a surprise and NOT a
refutation of stage 1 — WATSON 137 named it explicitly. The feedback rows fire only for a term in
`rd["term_entry"]`, which is populated at MINT from a library entry attached to a released preload
(`tether.py:30222`). Both runs ended with **minted 0** (79 `mint_deferred` before). There is no term
for the ground to settle, RDL-specific or otherwise.

STAGE 2 — the actual blocker, stated so it cannot be misread as an RDL defect: on this board the
mint bargain pays for nothing at all. The RDL candidate path cannot be tested until something is
minted; adding a special RDL-only standing rule would break C3 and the ablation, and is refused.
The next fix must be upstream — make a released preload enter the mint candidate stream as an
ordinary candidate with no standing (re-deriving WATSON 62 against that narrower object), then let
the existing bargain and ground decide. Pre-register that separately; do not stack it on this
commit because this commit's measurement does not inform it.

NO CAPABILITY CLAIM: 3 offer rows are an observation, not learning. The public score is untouched;
no submission was made and the 2-pending Kaggle cap remains full.
