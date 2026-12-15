WATSON 153 — wiring loop, tick 1: contact is barely term-fed, and the one fixable exit needs a fixture first

PROBE (`runs/rdl_probe/loop.jsonl`, ls20, 12 cycles, default arms, LOCAL wrapper):
  `conform/contact.py`:
    loop: 1 of 12 acted steps had a term feed the choice;
    by exit {'discriminate:goal': 1} of {'system0': 4, 'reflex': 3, 'probe:3a': 4,
    'discriminate:goal': 1}; by exit/role {'discriminate:goal/goal': 1,
    'discriminate:goal/route': 1}; route {'from-table': 1, 'from-term': 0};
    MC2 2112 resolutions, matches {}
  RDL rows: rdl_release 1, rdl_offer 7, rdl_untranslatable 145; no rdl_settle / rdl_refuse.
  The run's own end line: "minted 3, settled 5, refuted 0, closer 1" -- mint is NOT uniformly
  zero across runs (an earlier probe read minted 0). One run each; not a signal either way.

CONSUMERS READ AT THE WRITE SITES:
  - `fed` is consumed ONLY by `conform/contact.py`, a seat-side reading ("nothing in the agent
    reads it", its docstring). It is an instrument's input, not a learning signal.
  - `contact.py:47` recovers a bet's term from the BET ROW's own `bound` field by `signal_seq`,
    so the term identity already exists at the bet; the missing piece is press -> term.
  - `_probe_take` (`tether.py:26654`) is the only non-goal exit holding a term-bearing object:
    `p["slot"]` with `self.bound.get(p["slot"])` available at take time. `system0`, `reflex`,
    explore and draw presses have no term at all.

WHY NO CODE WAS COMMITTED: the loop's rule is commit only if a must-fail test was RED on the old
code and the probe quantity moved. A fixture for `_probe_take` (through `_took`) was not built in
this tick, so the wire is unverified. Committing on the probe alone would be stacking a patch from
an unscored hypothesis. Tree left clean at `c5a66037`.

NEXT TICK: build the `_probe_take` fixture first (a stub agent with `_probe_best`, `_took`, a bound
slot), assert `fed` names the bound term with role body, verify RED on the old code, then re-run the
same probe and expect the term-fed acted steps to rise from 1 toward 5 of 12. Do not touch a price,
a threshold or a submission.
