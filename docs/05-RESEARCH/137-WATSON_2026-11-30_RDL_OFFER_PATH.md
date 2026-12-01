WATSON 137 — RDL stage 1: make the offer path reach a real board

PRECONDITION MEASUREMENT (taken this session, not assumed): `arc_holdout.play('ls20', cycles=12,
led_path='runs/rdl_probe/rdl_ls20.jsonl')`, default arms (TETHER_RDL ON), LOCAL wrapper, 8,426 ledger
rows. RDL rows: `rdl_release 1`, **`rdl_offer 0`, `rdl_settle 0`, `rdl_refuse 0`**. Mint events:
`mint_deferred 79`, `mint_seeds 12`, `settle 4`, **minted 0**. The C5 feedback loop never fires.
This is on a real ARC board, not gridworld — the earlier "test-world limitation" reading is now
too narrow.

WRITE-SITE CAUSE: `tether.py:8889-8904` `_rdl_offers` records an offer ONLY when a released-preload-
attached entry `b` appears in the TOPK window AND there exists an *unattached plain entry with the
exact same base order* (`plain = {b for b,r,_e in keyed if r == (1,)}`; `if r[:1] != (0,) or b not
in plain: continue`). That is a doubly-accidental condition: it needs a tie broken by the release,
and it fires only once per preload. On ls20 no such pair appeared, so the C5 loop had no input.
Fig 9 :60 "Use filters for the budget and witnesses for the verdict" — an offer is a witness that
the release put an entry in front of the agent; it must name the event that actually happened.

DECIDES: does the RDL offer path execute on a real board? Not capability — the ground still settles
nothing when nothing is minted. This stage makes the loop OBSERVABLE; the next stage must make a
settled term reach it.

FIX (stage 1, L1): behind `TETHER_RDL_OFFER_ANY` (default ON, OFF byte-identical), emit `rdl_offer`
once per released preload whose attached entry ENTERED the asked TOPK window — no exact-equal plain
comparator required. Keep the C6 stamp and the no-standing/no-reach guarantee: an offer row is a
witness, not a verdict, and it adds nothing to the library. OFF keeps the old narrow condition.
Must-fail test with a stub ledger: keyed has only an attached entry, no plain equal; old code emits
0 rows, new code emits 1.

REFUTER (named before the run): after the change, re-run the same 12-cycle ls20 probe. If
`rdl_offer` is still 0, the offer path is unreached for a different reason (no attached entry in
any window) and this fix is withdrawn — do not tune the condition until the ledger says which
gate stopped it. `rdl_settle`/`rdl_refuse` staying 0 is EXPECTED in this stage because minted 0;
that is the next link, not a surprise.

No capability claim. No ground reading from the pooled score. The 2-pending Kaggle cap is full and
nothing here touches a submission.
