WATSON 113 — scale of the only score we have

`games.json` gives each sample game a normalization reference: asteroid_capitalist 5760 dollars,
blarglike score 902 with floor 1, cavebots 600 survival seconds, off_line 781 (seconds on line).
`gga/scoring.py` maps raw to [0,1] by `(value - floor)/(reference - floor)`, clamped, and averages
over the 16 public games.

So publicScore 0.007 corresponds, if spread evenly, to roughly 0.7% of each reference: about 40
dollars in asteroid_capitalist, ~7 points in blarglike, ~4 seconds of survival in cavebots, ~5
seconds on the line in off_line. It is not a partial success on a hard game; it is a near-idle run
across the set.

This is consistent with the source-derived defects already found and shipped but not yet scored:
fabricated control keys (WATSON 111), centre-only start clicks (WATSON 108), and a credit check that
could never fire (WATSON 97). Each would keep games at the idle floor. Their fixes are queued as
v4-v8; none has a score yet, so none is confirmed.

No capability claim beyond the measured 0.007. The scalar will decide whether the queue moved the
agent off idle; it will not say which game or which fix.
