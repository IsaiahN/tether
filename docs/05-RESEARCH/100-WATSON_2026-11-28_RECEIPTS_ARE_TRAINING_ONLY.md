WATSON 100 — the receipts file cannot diagnose the scored games (2026-11-28)

Both v3 and v4 receipt files have exactly 73 rows, cycles 1-73, **game counter 2 only**, key
`Space` on every row. The notebook's training cell plays one sample game for 20 s with a cap of
`int(seconds*5) = 100` turns and writes `self.core.receipts[-25:]` every 25 turns. 73 rows at
cycles 1-73 is that training pass, not the 32 scored games.

So the "group receipts by game" step of the heartbeat is BLOCKED by the instrument, not by the
agent: the file records the local rehearsal and carries no evidence about what the scorer's agent
did on the public 16. WATSON 99's 43 credits are real evidence that the credit check can fire, but
they are evidence from the rehearsal, not from the scored run. Both statements must stay separate.

WHAT WOULD UNBLOCK IT (one change, behind an arm): have the Agent append one compact row per game
to a fixed path that the harness includes in output, written from the SAME instance the scorer
uses; the row carries the game counter, acts emitted, keys tried, credits and regions. No game id
or title may enter any decision -- the counter is a record field, not an input (Fig 10 :268-270).

FIGURE CENSUS: Fig 10 (a verifier denied the evidence cannot verify), Fig 2 (provenance is not
right), Fig 9 (a null at a link is a block). No claim about the scored games from this file.
