WATSON 140 — RDL stage 2 measured: candidates reached the lookup, the bargain still paid for nothing

SAME PROBE, SAME ARMS (12-cycle ls20, local wrapper):
  stage 1 (WATSON 138): 8,554 rows · rdl_offer 3 · lookup rows 44 · mint_deferred 72 · minted 0 ·
                        rdl_settle 0 · rdl_refuse 0
  stage 2 (WATSON 139): 8,757 rows · rdl_offer 4 · lookup rows 50 · mint_deferred 70 · minted 0 ·
                        rdl_settle 0 · rdl_refuse 0
Offer counts in the `lookup` rows are present in both (3, 295, 13543, 2...), so candidates DID
enter the candidate set and offers WERE produced. The stage-2 path is reached, not dead.

REFUTER (WATSON 139): "If they stay 0 AND minted stays 0, read the gates at the write site
(candidate added? offered? minted?) before another change — do not tune the cap or the weight
against a number." Reading them:
  - candidate added: YES — rdl_offer 3 -> 4, lookup rows 44 -> 50.
  - offered: YES — lookup rows carry `offered` counts in both runs.
  - minted: NO — 0 in both; `mint_deferred` 72 -> 70.
So the stopping gate is the MINT BARGAIN, which WATSON 54/M2 declare a species change to edit
(`pays(cost,left,base)` is "the rule for naming what worked"). It is not the cap, not the weight,
not RDL's rank field. Tuning those against this number is exactly what the pre-registration
refused.

CONSEQUENCE: stage 2 does NOT close the C5 loop. `term_entry` is populated at MINT
(`tether.py:30222`); with minted 0 nothing can enter it, so `rdl_settle`/`rdl_refuse` cannot fire.
This is the same upstream starvation WATSON 138 named, now confirmed after candidates were made
visible. The user chose candidates-only over re-opening WATSON 62; that choice is respected and no
translator was built.

WHAT IS KEPT: the arm `TETHER_RDL_CANDIDATES` and its tests — it is a reached filter change, OFF
byte-identical, adds no standing and no grammar, and its measured effect is +1 offer / +6 lookup
rows with no ground effect. It is NOT a capability claim. No cap or weight was tuned.

WHAT WOULD BE REQUIRED NEXT (not built, not authorized): either the bargain pays for a candidate
(species change — refused), or the full corpus→Term translator (re-open WATSON 62 — the user
declined), or a different habitat where mint pays at all. Recorded so this cannot be misread as
"RDL works now".

No submission; no public-score claim; no capability claim.
