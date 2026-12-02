WATSON 143 — RDL translator pre-registration (WATSON 142 build)

BUILD: `library/rdl_token_map.json` — 14 EXACT card-token → existing-vocabulary mappings, each with
a cited source (grammar.py PRIMES/HEADS/TERMINALS or library/grammar.json substrate). Suffix and
homonym matches were deliberately excluded (`and → ELECTRICAL|AND` is a trap). `rdl_translate.py`
is a declared lookup: it emits a target only if the caller's live `known` set holds it, and records
every unmapped token as `rdl_untranslatable` (C2: recorded, never offered). Wired behind
`TETHER_RDL_TRANSLATE` (default ON, OFF byte-identical) into released tier-4 preloads; targets enter
at weight 0 and the existing bargain/ground judge them. No new atoms, no standing, no price change.
8 tests pass including OFF arms; ruff clean.

DECIDES: does the declared translation put card vocabulary into the lookup, and does any of it get
minted/settled? Not a capability claim.

REFUTER (before the run): re-run the same 12-cycle ls20 probe.
  - If `rdl_untranslatable` rows appear with a non-zero `count`, the translator is reached and the
    vocabulary gap is measured, even if no candidate settles. Report the counts.
  - If `rdl_untranslatable` is 0 AND no translated target appears in the ledger, the translator did
    not run on this board; withdraw, read the gate, do not tune.
  - `rdl_settle`/`rdl_refuse` staying 0 with minted 0 is the known upstream starvation (WATSON 140),
    not a refutation of the translation — but it must be stated, not hidden.
No submission, no score claim, no game id in a decision.
