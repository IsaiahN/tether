WATSON 144 — declared translator built, reached no cards: C4 holds tier 4 closed

BUILD (committed in this change): `library/rdl_token_map.json` — 14 EXACT token→existing-vocabulary
mappings with cited sources; `rdl_translate.py` — a provenanced lookup that emits a target only when
the caller's live `known` set holds it, and records unmapped tokens as `rdl_untranslatable` (C2).
Wired behind `TETHER_RDL_TRANSLATE` (default ON, OFF byte-identical) into released tier-4 preloads
in `_rdl_candidates`. Targets enter at weight 0; no new atoms, no standing, no price change.
8 tests pass including both OFF arms; ruff clean.

MEASUREMENT (same 12-cycle ls20 probe): 8,744 rows · `rdl_release 1` · `rdl_offer 6` · `settle 5` ·
**`rdl_untranslatable 0`** · `rdl_settle 0` · `rdl_refuse 0` · `minted 0`. The refuter in WATSON 143
says: if untranslatable is 0 and no translated target appears, withdraw — read the gate, do not
tune.

GATE READ (`rdl_release.released`): "Tier k > 1 ... is released when the settled count at tier k-1,
summed over sources, is at least MIN_SETTLED" (MIN_SETTLED=2). The translator only processes
RELEASED tier-4 preloads. Tier 4 cannot be released until tier 3 has 2 settled preloads; the run
had 5 settles overall, none shown to be tier 3, and `minted 0`. The +2 offers are variance in stage
2's candidate path, not translation. So the translator is correctly built and correctly STARVED at
C4 — it never got a card to translate.

CONSEQUENCE: the vocabulary gap measured in WATSON 141 is real but is not currently the binding
constraint. The C4 release gate and the upstream mint starvation (WATSON 140) come first. No release
threshold, cap, weight or price was tuned against this number — doing so would be a species change
(WATSON 54/M2) or a filter handing a verdict (Fig 9 :60).

WHAT WOULD REVERSE: a habitat/run where tier 3 reaches 2 settled preloads (then tier 4 releases and
the translator fires), or a figure-derived ruling that advances release. For now: no capability
claim, no score claim, no submission. The 2-pending Kaggle cap is untouched.
