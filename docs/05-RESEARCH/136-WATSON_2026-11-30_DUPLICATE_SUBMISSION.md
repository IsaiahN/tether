WATSON 136 — duplicate v11 submission: a watcher that acted instead of reporting

FOUND at the heartbeat 2026-11-30 15:07Z: two PENDING v11 submissions —
  59160639 13:52:24.407Z "v11 (audit fixes F1-F4)"  — the one I submitted manually
  59160794 13:56:33.843Z "v11 (audit fixes)"        — a DUPLICATE, four minutes later

CAUSE, at the write site: `C:\TETHER_RUNS\KAGGLE_GGA\watch_garc_agent_v11.ps1` — which I created by
copying the v10 watcher and string-replacing the slug — contains:

    if ($s -match 'COMPLETE|SUCCEEDED') {
        $r = (& $kaggle competitions submit ... -m 'Tether RSI pixel agent v11 (audit fixes)' ...)
        ...
    }

I submitted v11 manually at 13:52 after checking COMPLETE and 0 pending. The watcher was still
armed, saw the same COMPLETE, and submitted again at 13:56. The watcher template was inherited from
v2 and carried a SUBMIT ACTION that nobody re-examined. Every watch script v2-v11 has
`competitions submit` in it (`Get-ChildItem ... | % { $_ -match 'competitions submit' }` -> True for
all ten). This is exactly the documented failure: a check/instrument that ACTS instead of reporting
is untrustworthy, and an inherited file carries a behaviour nobody re-read (Ouroboros `40baceb2`
"INSTRUMENTS THAT LIE"; tether `conform/lint.py` "witness the boundary, not the decision").

CONSEQUENCE: both submissions are PENDING and Kaggle exposes no cancel/delete, so both will score.
The 2-pending cap is now full; no further submission is possible until one clears. Nothing can be
undone — a submission is a measurement in the ground, never rewritten (WATSON 133).

GUARD installed: future watchers are created from a template WITHOUT a submit action; a watcher is
a reporter, and submission is a separate, deliberate act after a fresh pending check. No watcher
process is currently running; every watch script has its `.done` marker.

RULE: never arm a reporter that can spend the submission allowance. Pre-register the refuter and
submit once, deliberately; do not let a polling loop act on 'COMPLETE'.
