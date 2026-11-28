WATSON 96 — first GARC ground reading: 0.007 (2026-11-28)

GROUND (read, not inferred): Kaggle submission 59049978, `Tether RSI one-loop pixel agent v3`,
status COMPLETE, `publicScore 0.007`. The public leaderboard CSV (603 scored teams, downloaded
from the competition API) has our row: rank 583, team 17434648, Isaiah Nwukor, submission
2026-11-28 11:19:12, score 0.007. Leaderboard top is 0.588 (Daniel Franzen); median of the top
twelve shown is ~0.37. So the agent is essentially at the do-nothing floor.

WHAT THIS SETTLES: the chain that ran end to end was the OFFICIAL starter's harness with our
pixel adapter. It completed all games and produced a ground score, so the wiring is real. The
reasoning is not yet: 0.007 means the region-residual loop, controls-from-brief and per-key
affordance did not produce meaningful progress on the 16 public games.

WHAT IT DOES NOT SETTLE: it is a public-set number averaged over 16 games by the competition,
not a per-game ground reading, and the private 16 are not visible. It does not tell us which
games moved and which did not. Under the project's own rule (per game, never pooled) the average
cannot locate the defect.

WHAT THE FIGURES SAY TO DO NEXT (Fig 9 :1057 "narrowing gets you close, the ground decides";
Fig 11 :328 "an improvement that does not change contact changes nothing"): do not fit the agent
to the average. Get the per-game receipts out of the run -- `garc_receipts.jsonl` is written every
25 turns and names each game, key, region count and credited effect -- and read which games the
agent actually acted on. A game with zero acts is a contact failure; a game with acts and no
score is a reasoning failure. Those are two different fixes and the pooled 0.007 cannot choose.

No code changed in this record. The score is a finding about the current agent, not about the
framework; a CPU-only agent that scores 0.007 has not demonstrated the capability claim.
