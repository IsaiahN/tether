WATSON 156 — wiring loop, tick 3: the draw's subject term reaches the fed list (COMMITTED)

WIRE: the draw exit (`choose`, the curiosity exit) aimed at a SLOT via `_curiosity_subject` and
dropped the term bound there. It now records `self._draw_fed = self._name_fed(subject, ...)` and the
step's fed block appends both `_probe_fed` and `_draw_fed`, each spent once. The entry builder is
extracted as `_name_fed(slot, why)`: a pure reading returning {kind: press, name: bound.get(slot),
slot, role: body, source: term|table}; `_probe_take` now uses it too (same behaviour as WATSON 155).
`system0` and `reflex` are left alone: their exits hold an object id and a stored form, not a
library term, so there is nothing to name.

MUST-FAIL (`tests/test_probe_fed.py`, P4/P5): `_name_fed` on a bound slot names the term with its
slot and source term; on no slot it names None and says table. Verified RED on the previous code
(`OLD has _name_fed: False`), GREEN after. Lint clean.

SAME PROBE, BEFORE / AFTER (ls20, 12 cycles, default arms, `conform/contact.py`):
  before (loop2.jsonl): 3 of 12 acted steps term-fed; by exit {'probe:3a': 2,
                        'discriminate:goal': 1}; MC2 2126 resolutions, matches
                        {'same-slot/body': 5, 'other-slot/body': 5}
  after  (loop3.jsonl): 8 of 12 acted steps term-fed; by exit {'draw': 3,
                        'discriminate:goal': 5}; by exit/role {'discriminate:goal/goal': 5,
                        'discriminate:goal/route': 5, 'draw/body': 3}; MC2 2066 resolutions,
                        matches {}
The exits vary run to run (system0 4 in both; draw 3, goal 5 here; probe 2 last time), so the
counts are not comparable fix by fix -- only the wire's own must-fail proves the change, and the
count is the pre-registered check, not a capability reading.

HONEST LIMIT: 4 of 12 presses still leave through system0 with no term. That exit has no library
term by construction; naming one would be fabrication. MC2 matching 0 this run (10 last run) is a
property of which resolutions had a fed pointer to compare, not a regression to chase.

The run minted 0 and settled 5. No price, threshold or submission was touched.
