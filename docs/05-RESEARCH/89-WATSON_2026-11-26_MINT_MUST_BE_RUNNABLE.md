WATSON 89 — the second break: a plan with no action serving it (2026-11-26)

RESIDUAL (effect terms): with the guard's want pinned (WATSON 88), cd82's routine no longer ends
`blocked`; it ends `unrealisable` at c30 and still does not settle or transfer.

DERIVATION (before the conclusion):
  - Fig 5: "the three guards, all of which must pass" / "Any one of them at zero stops the mint
    entirely." -> a body with no server is a zero support guard on the ACTION side.
  - tether.py:26041 (the code's own figure lineage): "AND A PLAN THAT CANNOT ACT IS DROPPED HERE,
    WHICH IS THE SITE `reach` NAMES." -> the gate was already declared; it was applied to the
    shelf but not to the candidate the composer had just built.
  - tether.py:21903-21907: `unrealisable` is a NON-TRIAL -- "the plan never got to run, so it says
    nothing about whether the plan works." -> catching it at execution spends a cycle and teaches
    the agent nothing; catching it at mint removes a candidate that could never be evidence.
  - Fig 9: "describe it before you go looking" -> the effect is named by the ledger's own ending,
    not by a new proxy.

MEASUREMENT: ground_pin_check.py with the pin ON (cd82, 90 cycles):
  pin rows 1; routine=1; routine_end at c30 outcome=`unrealisable`, blocked_why=None;
  routine body `expect(o48.col) {until(o48.col/8) {BECOME(o48.col,+)}}`;
  shelved routines 0, kind-forms 0. The ledger at c25 already carried `no_lever(o48.col,
  {ACTION6: 1}, "no lever found among these actions here")`, so the agent had the fact at mint.

CONCLUSION / RULING: apply `_runnable` (tether.py:24961, the shelf's read-only realisability
check) to each priced candidate at mint, behind `TETHER_MINT_MUST_BE_RUNNABLE` (default ON).
Refusal is a named ledger row `routine_unrealisable_at_mint`, not silence; OFF is byte-identical.
This does NOT replace per-step realisation (which must stay, for boards that re-map buttons).

ANCHOR: ground_pin_check2.log; tether.py:24961-24989, 26069-26085; speak.py (narratability);
tests/test_m2.py::check_mint_refuses_an_unrealisable_body (both arms).

FIGURE CENSUS: Fig 5 (three guards, product) · Fig 9 (describe the residual) · Fig 11 (contact:
a plan with no server has none) · Fig 13 (unreachable is a verdict, not silence). Strained: none.
