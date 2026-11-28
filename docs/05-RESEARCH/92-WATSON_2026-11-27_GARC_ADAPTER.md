WATSON 92 — the whitebox bridge from the Tether loop to GARC's 11 tools (2026-11-27)

QUESTION (effect terms): the new competition gives pixels + a controls brief and 11 tools, runs at
20 fps with a decision every 200 ms, and never tells the agent a game's identity for 28 of 32 games.
What is the smallest agent that (a) is the Tether loop, (b) scores above doing nothing on unfamiliar
games, and (c) keeps every decision inspectable? Options: (1) reuse the ARC env code with a pixel
shim -- wrong, because ARC slots are grid objects and these are web pages; (2) an LLM planner --
forbidden by the project rule and it pauses the game; (3) a pixel-level residual loop in the same
one-loop form, emitting the brief's own named keys through the interface.

DOMAIN CENSUS:
  R: arity 1 (one frame pair) · symmetry broken (we see, then act) · scale 200 ms/decision, 10 min/game.
  - perception domain: actors = pixels / frame pairs / brief; currency = change; anchor = the frame.
  - loop domain: actors = residual / bet / mint; currency = two prices (bits, time); anchor = next frame.
  - action domain: actors = tool/params; currency = accepted action; anchor = obs.last_action.
  - union: perception ∩ action = the affordance ("what did my press move"), its own loop.
  - order (Fig 3): perceive → residual → affordance → act → next frame.

TETHER (primary, verbatim from the SVG extraction):
  - Fig 1 :192 "Everything in contact with the residual: actors, conditions, relations. Enumerated,
    never [sampled]" -> enumerate the frame's changed regions and the brief's named controls, never
    guess a hidden game type.
  - Fig 1 "residual R indexed by object slot / a global R near zero with one live slot residual is a
    legal state" -> keep the per-region residual, never average the whole screen.
  - Fig 5 :830 "The acceptance test is a bargain, not a threshold" -> a learned key→effect claim is
    kept only when it predicts the next frame's change better than saying nothing.
  - Fig 11 :328 "An improvement that does not change contact changes nothing" -> a brief's key that
    is never pressed is not an affordance; press it and read the frame.
  - Fig 9 :1057 "narrowing gets you close, the ground decides" -> the game's own score is the only
    verdict; screen change is a filter for what to try, never a score.
  - Fig 2 :260 "Provenance shows a ruling was reached legitimately. It never shows it was right"
    -> every emitted action names the residual and the affordance that selected it.
  Verdict: TRIANGULATED (Fig 1 + Fig 5 + Fig 11 + Fig 9) -- a pixel-pair residual, per region,
  choosing among the brief's named keys, with a receipt per decision; no game identity, no LLM.

WORLD (secondary): Harlow's learning sets (Torsell & Barrett, Synthese 2024) show that the transferable
object is a METHOD (win-stay/lose-shift on the salient dimension), not a trained response; Singley &
Anderson (1989) localise transfer to shared productions. Both predict that what should cross from ARC
to GARC is the LOOP and its affordance table, not ARC's grid vocabulary or a trained policy.
  URLs: https://link.springer.com/article/10.1007/s11229-024-04649-1 ;
         https://www.hup.harvard.edu/books/9780674903401

CONCLUSION: implement `kaggle/gga_adapter.py`, a standalone one-loop agent that
  - decodes obs.image/obs.frames to uint8 frames, quantises to a coarse grid, computes per-region
    frame-difference residuals (count, bbox, centroid, colour delta);
  - parses the controls brief for named keys and mouse affordances, keeping them as an enumerated
    action set (no hard-coded per-game policy);
  - maintains a per-(game, key, region-kind) affordance table paid by observed frame change;
  - emits Action(tool="press_key"|"hold_keys"|"click"|"move"|"skip", params=...), one receipt per step;
  - resets per-game state when obs.elapsed_s drops near zero.
It imports the shipped tether code for its book/standing/bargain machinery where compatible; the
notebook attaches `tether-arc-agent-code` and `tether-arc-agent-lineage` as before.
  cost if wrong: a loop that scores 0 on all 32 games -- reversed by a per-game ground reading above
  the do-nothing floor; undoable: yes, a separate notebook and dataset version.

FIGURE CENSUS: Fig 1 (residual per slot) · Fig 3 (order) · Fig 5 (bargain) · Fig 11 (contact) ·
Fig 9 (ground decides) · Fig 2 (provenance). Strained: none.
