WATSON 146 — the translator now runs on every released preload; corpus reaches search, and the bargain still decides

CHANGE (L1, same arm TETHER_RDL_TRANSLATE): WATSON 144's gate read showed tier 4 never releases
while tier 3 has no settled preloads. C4 is what decides usability, so translation now applies to
EVERY released preload regardless of tier (tier 1 releases at birth), computed once per preload and
cached in `rd["translated"]` rather than per lookup. No standing, no atom, no price change; the
declared exact token map is unchanged.

MEASUREMENT (same 12-cycle ls20 probe):
  before (tier-4 only): rdl_release 1 · rdl_offer 6 · rdl_untranslatable 0 · minted 0
  after  (all tiers):   rdl_release 1 · rdl_offer 4 · rdl_untranslatable 145 rows (2,518 tokens) ·
                        settle 4 (general) · minted 0 · rdl_settle 0 · rdl_refuse 0
The refuter in WATSON 143 asked for rdl_untranslatable > 0 with counts: it is 145 rows / 2,518 tokens.
The translator is REACHED and the vocabulary gap is now measured on the live corpus, not inferred.

WHAT DID NOT MOVE: minted stays 0, so `term_entry` stays empty and the C5 feedback (`rdl_settle` /
`rdl_refuse`) still cannot fire. That is the unchanged mint bargain, not the translator. The RDL
side is now as far as it goes without editing `pays(cost, left, base)` (a species change, WATSON
54/M2) or admitting new atoms (refused, WATSON 142).

NO CAPABILITY CLAIM: corpus vocabulary is reaching the search; nothing yet shows it changing a
settled action. The public score is untouched; no submission was made.
