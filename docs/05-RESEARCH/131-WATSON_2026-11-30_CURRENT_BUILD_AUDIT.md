WATSON 131 — current-build failures found against the all-branch record

AUDIT METHOD (WATSON 130's trigger M7: go to the write site): read `kaggle/gga_adapter.py` in full,
then each candidate against the live protocol at `C:\TETHER_RUNS\GGA_DATA\expanded\gga\protocol.py`
and `gga/game.py`/`gga/gateway.py`, then each test fixture. Four instances of documented failure
modes are present NOW. Each gets its own fix, its own must-fail test and its own commit.

F1 — THE RANKING HAS NO CONSUMER (Ouroboros `5f96e214`: "THIS ARCHITECTURE RELIABLY BUILDS
PRODUCERS AND UNRELIABLY WIRES CONSUMERS"; tether `ae86eb0f` built-but-never-wired).
`gga_adapter.py:248-257` defines `rank(k)` — including the WATSON 119 method-carry head start —
and computes `scored = sorted(self.keys, key=rank)`. `:260` then picks `free_untried[0]` or
`free[0]`, i.e. the FIRST KEY IN ORIGINAL BRIEF ORDER. `scored` is referenced once more, at
`:260` as `not scored` (a boolean). So no credit and no carried method can ever change a pick.
This is why WATSON 119's method carry could not move the ground: it was built and reached, and
its output was discarded. COMBAT: make the pick iterate the ranked order. Fig 11 :328 "an
improvement that does not change contact changes nothing" — the fix changes contact.

F2 — THE HELD-KEY READ LOOKS AT A FIELD THAT NEVER ARRIVES (Ouroboros's declared dominant
failure, `40baceb2`: "INSTRUMENTS THAT LIE"; tether `031bff26`: "the count assertion has been
matching nothing, and the sheet cited it as working"). `gga_adapter.py:239` reads
`la.get('protocol')`... precisely `la.get('program')`. The live protocol says `last_action` has
`tool/ok/error/received_frame/run_frame/wall_latency_s/frame/replaced/dropped/notice` — NO `program`.
`gga/game.py:526` and `gateway.py:93-95` put `held` and `program` at the TOP LEVEL of the
observation, as separate fields. WATSON 104 claimed `last_action.program` was "the keys/buttons
currently held" and wrote a test whose fixture supplies exactly that synthetic field — so the
test passes against a field the real harness never sends. That is a synthetic solve proving
wiring and never capability (Fig 11). COMBAT: read `obs.held['keys']`, normalise with the
harness's own convention (`protocol.normalize_key`: "A"→"a", "space"→"Space"), and remove the
`or list(self.keys)` fallback that reinstates every held key. Use `wait(release_inputs=True)`
when every candidate is held — restore contact, never give up (Fig 11).

F3 — NEW GAME DETECTED BY A CLOCK THRESHOLD, WIPING THE BOOK (`elapsed < 0.5` at `:196`).
`gga/protocol.py:elapsed_s` is "game seconds since this game's episode started ... starts again
near 0 when the same Agent is handed the next game". A threshold cannot distinguish a new game
from an early step in the current one: every observation in the first half-second re-runs
`new_game`, clearing `aff`, `receipts`, `idle`, `step_no` and incrementing `game`. That is the
wiped-books failure the record names (stale-by-success / history destroyed). COMBAT: detect the
context boundary by the clock going BACKWARDS (`elapsed < self._last_elapsed`) or no previous
frame — a context-key change from contact, not a clock value treated as an identity (WATSON 01
case 10; `A6i`: check what a name means in both places).

F4 — `explore` IS DECLARED AND STORED, NEVER READ (`__init__(..., explore=0.35)` at `:111`,
`self.explore = explore` at `:113`; zero other occurrences). A dead knob is a producer with no
consumer and a half-mechanism. COMBAT: remove it. Do not invent a use for it.

ORDER: F1 (contact), F2 (contact), F3 (record integrity), F4 (dead knob). One must-fail test
each; no arm stacking; no causal claim from the pooled score. No code change is made by this
record. The v10 measurement and the finalist rule are untouched.
