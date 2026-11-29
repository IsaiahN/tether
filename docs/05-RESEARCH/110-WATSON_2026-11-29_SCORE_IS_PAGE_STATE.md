WATSON 110 — the score is a privileged page-side reading, not pixels

`gga/game.py::get_score` (read as a single file from competition data) does not look at the agent's
screenshot. It calls `self._browser.read()` -- a page-side state reader installed in the game -- and
returns `self._normalized(self._best)`, the run's **best validated reading** of the game's own
state. Its docstring: "None while nothing trustworthy can be read; 0.0 until something is earned (a
menu/setup/loading poll does not erase it)". `gga/scoring.py` then raises the floor to the idle
agent's score, so idle = 0 exactly.

Together with WATSON 107 (mean over games of normalized best readings) and WATSON 103 (no score in
`Observation`), this settles what 0.007 can mean: across the 16 public games, the agent almost never
produced a validated in-game reading above the idle floor. The most parsimonious explanation already
found in source is WATSON 108's: two sample games start only by clicking PLAY at a position, and the
old adapter clicked screen centre. That fix is shipped in v7 but has no score yet.

This is a claim about where the ground comes from, not a claim that v7 works. A rise in v7's scalar
would be consistent with the click-start hypothesis; a flat score would refute it and mean the
menus are not the binding problem.

No code changed; no score claim beyond v3's 0.007.
