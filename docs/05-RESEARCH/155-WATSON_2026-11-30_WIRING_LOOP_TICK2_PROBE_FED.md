WATSON 155 — wiring loop, tick 2: the probe's bound term reaches the fed list (COMMITTED)

WIRE: `_probe_take` (`tether.py:26654`) held `p["slot"]` and `self.bound` at take time and dropped
both. It now records `self._probe_fed = {kind: press, name: bound.get(slot), slot, role: body,
source: term|table}` and the step's fed block appends it once and clears it (reset at the step's
per-step clears). No price, threshold, arm-less behaviour or submission was touched; the consumer
(`:32412`) already skips a None name, so a table route is unchanged.

MUST-FAIL (`tests/test_probe_fed.py`): P1 a taken probe names the bound term with role body and
slot; P2 no bound term -> the entry exists, names None, says table; P3 the entry is spent once.
Verified RED on the previous code (`OLD has _probe_fed: False`), GREEN after.

SAME PROBE, BEFORE / AFTER (ls20, 12 cycles, default arms, `conform/contact.py`):
  before (loop.jsonl):  1 of 12 acted steps term-fed; by exit {'discriminate:goal': 1};
                        MC2 2112 resolutions, matches {}
  after  (loop2.jsonl): 3 of 12 acted steps term-fed; by exit {'probe:3a': 2,
                        'discriminate:goal': 1}; by exit/role {'probe:3a/body': 2,
                        'discriminate:goal/goal': 1, 'discriminate:goal/route': 1};
                        MC2 2126 resolutions, matches {'same-slot/body': 5,
                        'other-slot/body': 5}
The run also minted 2 and settled 8 this time (earlier runs: minted 0 and 3). One run each, so this
is NOT a capability signal -- only the wire's count moved, which is what was pre-registered.

HONEST LIMIT: this closes the pointer from a probe press to its bound term, nothing else. 9 of 12
presses still leave by exits with no term (system0 4, reflex 4, draw 1). `other-slot/body 5` says the
named term was also bound on another slot -- two bindings, two loops; the reading keeps them apart
and no number is pooled.

NEXT: the remaining exits are the between-tick target. Do not chase the minted count in one run.
