WATSON 163 — v12: re-test the notebook on GARC from HEAD, and the daily policy

USER, 2026-12-16: "this is only because you arent submitting it daily/updating the notebook to be
submitted for retest on GARC daily".

FACT: no submission since 2026-11-30; the v11 kernel was built from code dataset v14 (commit
83878842). Since then the adapter gained method persistence (WATSON 147) and the Tether agent
gained the probe/draw fed wires (155/156), the series hold (161), the RDL offer/translate wires
(137-146) and GARCWorld (158/159). A scored run has never seen any of them.

THIS SUBMISSION (v12): rebuild the code dataset from HEAD, push `tether-rsi-garc-agent-v12` with
the unchanged notebook, wait for the kernel to be COMPLETE, and submit ONCE (the pending cap is
0). No duplicate: the ref is new and the code differs.

PREDICTION: none in direction or size. The GARC-visible delta since v11 is small (the adapter's
method persistence), and one pooled scalar over stochastic games cannot attribute a mechanism
(WATSONs 119/120). The run's value is as a fresh reading of HEAD, not as a claim about any L1.

REFUTER: if v12 lands inside 0.004-0.017, it separates nothing -- report it as one more reading in
the band and do not attribute it to any change. A reading outside the band is CONSISTENT with the
accumulated changes, never proof of one.

DAILY POLICY (what changes from "not submitting"): one scored re-test per day of the current
HEAD, under the same rules -- rebuild the dataset, push a new kernel version, submit once, never a
duplicate, never more than the day's allowance, and always record the reading without causal
attribution. The final-submission slots (up to 2) are reserved and chosen by the pre-registered
finalist rule at the end, not by these daily readings.
