WATSON 111 — the brief parser reads prose as keys and misses the real controls

GROUND: fed the four real `games.json` briefs through `controls_keys` (this tick):
  asteroid_capitalist -> ['Home', 'A'] + click
  blarglike           -> ['A']
  cavebots            -> ['A', 'W', 'S'] + click
  off_line            -> ['Space']
What the briefs actually say: "Use WASD or arrow keys to fly" (asteroid_capitalist), "use the arrow
keys for one grid step per press" (blarglike), "Arrow keys scroll" (cavebots), "use the arrow keys
to steer" (off_line).

CAUSE (write site `kaggle/gga_adapter.py::controls_keys`): it regex-matched every _NAMED token
case-insensitively, so the ordinary word "home" in "Fly home through" became the `Home` key, and
`\b([wasd])\b` matched the article "a" and stray letters in prose. Meanwhile the literal tokens
"WASD" and "arrow keys" match neither, so the real movement keys were never offered. blarglike's
only affordance was `A`, a no-op -- another structural reason it stayed at the idle floor.

DERIVATION: Fig 9 "describe the effect before you go looking" -> the brief must be read as a
control list, not a bag of words. Fig 1 "residual indexed by slot" -> each advertised control is a
separate candidate; fabricated ones crowd out real ones. Fig 11 "capability is agent-and-habitat"
-> a key the game does not bind has no contact.

FIX (L1): drop ambiguous named keys from prose matching; parse "arrow keys" into the four Arrow
keys and "WASD" into W/A/S/D explicitly; keep click detection. Must-fail tests use the real briefs.

FIGURE CENSUS: Fig 9, Fig 1, Fig 11. Strained: none.
