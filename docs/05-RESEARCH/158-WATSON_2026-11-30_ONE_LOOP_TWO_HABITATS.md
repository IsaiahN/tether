WATSON 158 — one agent, two interfaces: the GARC adapter is a second brain and must become thin I/O

USER, 2026-11-30: "thats a big problem. this is a general agent. the only thing that should have been
'different' is the interface because there might be a different input set, but the 'logic' should
all be in the same individual agent ... big problem"

THE PROBLEM, MEASURED: `kaggle/gga_adapter.py` imports `io, os, re, json, defaultdict, numpy` and
nothing from the Tether stack; the GARC notebook loads only that file. On ls20 the tether agent
holds objects as slots, tracks permanence by overlap, mints, prices and settles; the GARC agent
holds a 282-line region-diff loop. Same name, two agents.

DOCTRINE: the only legitimate distinction is THIN I/O, detected contingently per step, never used
as a label. A different input set (pixels, mouse, keys, a clock) is exactly that -- an interface
question -- and nothing about it requires a different logic.

THE CONTRACT THE AGENT ACTUALLY NEEDS (enumerated from `tether.py`, not assumed):
  env.observe (20 uses) · slot_owner (14) · derived (10) · objective (5) · attribute_of (2) ·
  locus_masks (2) · step (2) · actions (2) · slots (2) · derive (1) · transform (1) ·
  arrival_resolve (1)
  iface.realise (25) · table (11) · cell_of (5) · adjacent (5) · last_words (4) · unrealised (3) ·
  situate (2) · note_break (2) · effect_ties (2) · chooser (1) · kind_of (1) · verdict (1) ·
  alive (1) · known_split (1) · known_forms (1) · note_sent (1) · audit (1) · board_n (1)

PLAN (Fig 3: each link consumes what the one above produces; Fig 11: the habitat is what the agent
can act on):
  1. GARCWorld: implement the env protocol over the gateway's Observation/Action. observe -> a grid
     of colour indices (the decoded frame) plus the brief as domains; slots from `arc_percept`'s
     own segmentation; slot_owner/derived/attribute_of from its objects; step -> one tool reply.
     No game id, title or genre (the existing adapter already obeys this).
  2. GARCIface: implement the iface protocol over the tools (click / press_key / sequence / wait),
     with `realise` mapping an Intent to a tool call. This is where "mouse, keys, timing" lives.
  3. The notebook runs `tether.Agent` against those two, exactly as `arc_holdout` does for ARC.
     `gga_adapter.py` shrinks to the translation and is no longer a second loop.
WHAT MUST NOT TRANSFER: game identity, the harness's timer as an agent number (arc_run's cap rule),
and any score -- the ground stays the gateway's scalar.

FIGURES: Fig 1 per-slot residual A · Fig 4 :773 methods across habitats A · Fig 9 one loop A ·
Fig 11 agent-and-habitat A · Fig 12 two currencies A. Strained: none.

FIRST BOUNDED STEP (next L1, not built here): `GARCWorld.observe` returning the same shape
`ArcWorld.observe` does for one frame plus the brief, with a must-fail test: a synthetic screen
with two objects and a colour change must yield two stable slots and one changed colour reading,
with no game id anywhere.

COST IF WRONG: the interface is rebuilt around a protocol the Agent changes later; undoable
(the adapter is kept until the new path passes the same local run); reversed by the first game
where the unified loop cannot express what the adapter did.
