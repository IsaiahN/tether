WATSON 107 — what the only participant-visible ground actually measures

Read `gga/scoring.py` from competition data (single-file download, no 774 MB fetch):
  - line 1: "Trusted scoring: raw metric -> [0,1] per game -> mean over the games."
  - line 3: the raw metric is "the run's best reading of the game's own state".
  - `normalize` line 58: `(value - floor) / (reference - floor)`, clamped; `floor_of` line 74-78
    raises the floor to `scoring.idle`, "the lowest raw score of the idle agent, which presses
    nothing", so **doing nothing scores exactly 0 by construction**.

So our 0.007 is not a weak version of a good agent: it is essentially the idle floor averaged over
the 16 public games. The scalar can decide only the coarse question "did a later submission move
above idle"; it cannot say which games, which actions, or which of the stacked fixes did it.

The submission queue is the binding constraint now (WATSON 106: two pending blocks a third).
v4 (credit fix) and v5 (ledger) are pending; v6 (refusal fix) waits. When their scores arrive:
  - score ~0.007 for all three -> none of the fixes changed contact; stop stacking small patches.
  - a rise for v4 and v5 and v6 -> the bundle helps, but no attribution to one mechanism.
  - a rise only at v6 -> supports the refusal residual specifically only if v4/v5 stayed flat.

No capability claim beyond the measured 0.007. The task's own doctrine says the ground decides.
