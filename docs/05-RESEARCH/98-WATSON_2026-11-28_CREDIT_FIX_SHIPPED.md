WATSON 98 — the credit fix is shipped; waiting on the second ground reading

After WATSON 97's L1 fix, this tick:
  - rebuilt `tether-arc-agent-code` from `fcb17e97` (1011 files, manifest `1eff09a4…`) and
    uploaded it (dataset `lastUpdated 2026-11-28T21:55Z`);
  - published `thezetaproject/tether-rsi-garc-agent-v4-credit-fix` v1 (RUNNING), which loads the
    corrected adapter from that dataset;
  - armed a detached watcher to submit v1 when the kernel reports COMPLETE.

The first submission (v3, 59049978) remains the only ground: publicScore 0.007, rank 583/603.
No second score yet. The change is verified only by the must-fail test and the adapter's own
receipts; a claim that it improves the score would be a claim beyond the ground.

WHAT WOULD REFUTE THE FIX: v4's receipts still show `moved == baseline`, or credits stay 0 with
normal frame motion; then the diagnosis was wrong and the 0.007 is explained elsewhere.
WHAT WOULD CONFIRM IT ONLY PARTLY: credits > 0 but score still ~0 -- learning fired but did not
translate into game progress, which is a different (reasoning/action) defect.

FIGURE CENSUS: Fig 5 (bargain must be paid), Fig 11 (contact), Fig 2 (ground decides). No score
claimed past v3.
