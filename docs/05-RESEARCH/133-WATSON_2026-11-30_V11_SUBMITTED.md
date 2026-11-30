WATSON 133 — v11 submitted

ACTION (user, 2026-11-30): "rebuild and submit."

CHAIN, all checks before the submit:
  - Pre-registration WATSON 132 committed first (`83878842`): decision, prediction (NO directional
    claim), refuter, precondition and population all named before the run.
  - Code dataset `thezetaproject/tether-arc-agent-code` rebuilt from HEAD `83878842`: 1,046 files,
    manifest `ebdab3c745853245a6f549015be1b3c7531ab227596ace4f6e412c30dc21f812`. Version 14
    published `2026-11-30T13:44:42.177Z` (verified by the API, not assumed from the upload command).
  - Kernel `thezetaproject/tether-rsi-garc-agent-v11-audit-fixes` pushed, version 1, status CHECKED
    COMPLETE before submission; title and id made to resolve to the same slug (the v10 mismatch
    is not repeated).
  - 0 PENDING at submit time and no duplicate ref (WATSON 106 satisfied). 4 submissions remaining
    today after this one.

SUBMISSION: ref **59160639**, 2026-11-30 13:52:24.407Z, status PENDING. Watcher
`watch_garc_agent_v11.ps1` armed; no `.done` marker yet.

WHAT IS IN v11: F1 ranking consumed, F2 held keys read from top-level `obs.held` with harness
normalisation, F3 game boundary by clock reset, F4 dead `explore` knob removed (WATSONs 131 and
commits `3e8eeb2b`, `5b7c9e8e`, `07296c4b`, `231ec941`). Four code-state fixes in ONE build, no
other patches stacked. Every one had a must-fail test verified RED on the previous code.

WHAT IS NOT CLAIMED: no capability claim, no causal attribution, no prediction that the pooled
score must rise. The refuter in WATSON 132 stands unchanged: a score in 0.004–0.017 with no
receipt-level evidence means no measured ground effect; below 0.004 refutes shipping this build;
above 0.017 is consistent, not causal. Finalist remains v8 (59102458) until v11 lands — ranked by
public score, ties by earlier ref, never by fix count. The number is not signal.

The lineage dataset was NOT touched by this rebuild; only the code dataset was versioned.
