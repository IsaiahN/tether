WATSON 118 — the local harness cannot score either

Downloaded the full competition data (372 MB zip, 725 entries) and installed Playwright Chromium;
all four sample games ran locally through `gga.game.Game` with the real adapter. Every
`get_score()` returned `None`.

CAUSE (read, not guessed): `gga/readers/__init__.py` says "Score readers, withheld from the
participant dataset. The real package enumerates every game id ... so it is not shipped here. A game
with no reader is simply unscored: gga/game.py does READERS.get(game_id) and handles None
throughout. Scoring happens in the gateway container, which receives the full package." Confirmed:
`READERS` is empty.

So WATSON 103 generalizes: not only is there no score in the Observation and no rerun output in
kernel files, the participant copy of the harness has no reader at all. Ground is exclusively the
leaderboard scalar. Local runs remain useful for *behaviour* (did a click change the frame, which
keys were tried, were actions accepted) but never for a per-game score.

The local runs did show the fixed adapter reaching the right controls per brief (off_line Space +
arrows, blarglike arrows, cavebots and asteroid click-grid + arrows/WASD), at 76-149 turns per
0.5-minute episode. That is a contact-level observation, not a score.

STATUS: left UNCOMMITTED at focus STALL 5; lands with the next genuine L1.
