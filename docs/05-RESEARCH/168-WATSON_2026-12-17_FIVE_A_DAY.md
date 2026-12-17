WATSON 168 — submission cadence changed by the user: five spread slots a day

USER, 2026-12-17: "change the submission automation to spread out to 5 per day".

MEASURED CAP: the v12 submit on 2026-12-16 (first that day) returned "4 submissions remaining
today" -- the daily allowance is 5. Kernel pushes and local runs do not count against it.

CHANGE: `Daily GARC retest (09:00)` (aut_280531c18001ZMkLCIHVQ4LBfa) DELETED and replaced by
`GARC retest spread (5/day)` (aut_2831b18670012UHo5oaMF9uQXE), cron `0 1,9,13,17,21 * * *`
America/Chicago, next firing 2026-12-17T09:00-06:00. No in-place edit tool exists, so the
replacement was created and verified before the old one was deleted.

PER SLOT: clean-HEAD + full-checks gate; dataset reused when its marker commit already equals
HEAD (no duplicate upload), rebuilt+verified otherwise; a slot-unique kernel slug
(`...-daily-YYYYMMDD-HHMM`), COMPLETE checked before submitting; submit once only if fewer
than 5 submissions are dated today (UTC) and fewer than 5 are PENDING; token from the file
into the environment only, never printed.

WHAT FIVE A DAY BUYS, STATED PLAINLY: turnaround. Each scoring run takes ~5-8 h, so a new HEAD
can be scored the same day it lands and repeated same-HEAD readings now characterize the noise
band directly (the same kernel family has scored 0.014, 0.017 and 0.011). It does NOT buy
signal about mechanisms: one pooled scalar is not signal (WATSONs 119/120), five pooled scalars
are five readings of the band, and no daily maximum is ever attributed to a change.

UNCHANGED: no duplicate kernel slug ever; finalist remains v8 ref 59102458 by the
pre-registered rule, not by any daily reading; WATSON 163's refuter posture carries over.
