WATSON 139 — RDL stage 2 pre-registration (candidates-only)

DECISION MADE (user, 2026-11-30): "go with rec" — the candidates-only route from the pros/cons,
NOT re-opening WATSON 62's refused corpus→Term bridge.

FIX: `TETHER_RDL_CANDIDATES` (default ON, OFF byte-identical). At the lookup, a RELEASED preload
contributes the library entries it already attaches to (420 ATTRIBUTE_INDEX names; all 1494
preloads have 336 usable with attaches) to `lit` at weight 0.0, capped at 8 per lookup, never
duplicating an already-lit entry. These are entries already in the library — no new Term compiler,
no gate override, no standing, nothing added to the grammar. The usual tier/overlap order, reach
verdict, bargain and ground decide. `_rdl_rank` and `term_entry` already consume these entries, so
a minted term can now generate `rdl_settle`/`rdl_refuse` feedback. Arms registry and 5 must-fail
tests pass; OFF arm returns no candidates; ruff clean.

DECIDES: does a released preload's attached entry reach MINT, so the ground can settle it and the
C5 loop closes? Not capability — no claim that a public score must move.

REFUTER (named before the run): re-run the SAME 12-cycle ls20 probe used in WATSONs 137/138.
  - If `rdl_settle` or `rdl_refuse` fires at least once, the candidate path reached the ground;
    report the count and the term, never as a score claim.
  - If they stay 0 AND minted stays 0, read the gates at the write site (candidate added? offered?
    minted?) before another change — do not tune the cap or the weight against a number.
  - If candidates enter `lit` but no offer is produced, the blocker is the reach/offer gate, not
    RDL; record that and stop.
No standing from parsing (C3), no answer encoded, no game id in a decision. No submission — the
Kaggle 2-pending cap is full and no kernel is rebuilt by this change.
