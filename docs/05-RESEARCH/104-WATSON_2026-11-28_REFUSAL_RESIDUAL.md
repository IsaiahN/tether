WATSON 104 — the adapter ignored the harness's refusal report

RESIDUAL (effect terms): the agent repeats a control even when the harness says the reply was
refused or lost, and can stack a key that is already held. The evidence is handed to it every step.

SOURCE (gga/protocol.py, fetched as a single file from competition data, read this tick):
`last_action` carries `{"tool", "ok", "error"}` (ok false when refused), `dropped` entries with
codes `input_failed` / `release_failed` / `reload` / `relaunch`, and `program` = the keys/buttons
currently held. The adapter read only the pixels and never looked at any of it.

DERIVATION:
  - Fig 1 "residual R indexed by object slot" / "Everything in contact with the residual" -> a
    refusal is a residual already in contact; ignoring it discards evidence for free.
  - Fig 5 :830 "The acceptance test is a bargain" -> a refused action must not earn a credit; it
    did not run, so crediting it prices a move the ground never made.
  - Fig 11 :328 "an improvement that does not change contact changes nothing" -> re-pressing a
    held key changes no contact, so it must be set aside for a different control.
  - Fig 9 "describe it before you go looking" -> the refusal is named by the harness, not guessed.

FIX (L1, arm-free behaviour change behind the existing adapter): read `last_action`; on `ok is
False` or non-empty `dropped`, increment a per-key `refused` count and subtract one credit; exclude
keys already in `program` from the next pick. Two must-fail tests pass (7/7 adapter tests), ruff
clean. No game id or title enters a decision.

This is a receipt-level improvement, not a ground result: v4/v5 scores are still pending.

FIGURE CENSUS: Fig 1, Fig 5, Fig 11, Fig 9. Strained: none.
