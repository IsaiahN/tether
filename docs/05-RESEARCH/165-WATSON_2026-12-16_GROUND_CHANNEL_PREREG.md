WATSON 165 — first L1: restore the ground channel to GARC perception

RESIDUAL (effect terms): on the title screen the agent presses ArrowLeft ~81 times and Space once;
the last credited booking is turn 21 and residual is 0 from turn 28 to 99. It never differentiates
on-line from off-line, or blue squares from orange blocks. The consequences that should shape a
press do not arrive at the press.

DERIVATION (figures, verbatim; `docs/01-FOUNDATIONS/03-FIGURES_TEXT.md`):
  Fig 1 :6-7, :23  "ground: RLVR / the only metric" ; "The ground enters as the only metric."
  Fig 2 :29-30      "An anchor is whatever settles the question and does not change its answer
                    because of what any frame thinks."
  Fig 10 :24-28     "the ground does not decay, the channel does — stale percepts, dropped
                    transients, saturated metrics, pooled readings ... → keep the anchor reachable."
  Fig 3 :7-11       "vocabulary ... terms for what things afford" ; "the objective ... it can say
                    what would count as progress here, in its own terms."
  Fig 12 :111-113   "A vocabulary without bonds can name a state and cannot name a route to one.
                    A goal is a comparison. Progress is a subtraction."
  Fig 11 :39-40     "capability is a property of agent-and-habitat, never of the agent alone."
  Triangulated (Figs 1/2/10/11); no outward frame needed — the figures answered.

ANCHOR (measured): `gga/protocol.py:101-139` Observation has image/elapsed_s/info/frames/held/
last_action — no score, health or reward. `garc_world.py:150-154` progress 0.0, "an honest zero".
`gga_adapter.py:238-286` credit is region pixel-change `moved > base + 8` against the previous
interval's own motion. games.json off_line spec: score = time on line, Space starts/restarts.

FIRST CHANGE (one L1, smallest the figure requires): give GARC perception a per-step ground
reading of the game's OWN counter — the score/health the screen already renders — so the loop can
range its bets against the anchor instead of against its own pixel instrument. The agent still
forms its own hypothesis and composes its own action; the reading is a MEANS (inheritance/
perception), never a goal, a skill map, or an answer. No game id is read by any decision.

PRECONDITION (panel must be capable of showing it, checked before the run):
  - a local run whose frame shows a changing score/health counter; the reading must change at
    least once in the episode. If it is flat across the whole run, the treatment cannot show.
  - the treatment must EXECUTE: report the count of ground-reading slots actually populated per
    step, not merely that the reader exists.

PREDICTION (behaviour, not score): after the reading is live, per-key credited rates stop being
identical run after run, and a dead key (Space) is re-tried at a phase change. No direction or
size of any Kaggle number is predicted.

REFUTER: if the per-key tried/credited table is byte-identical across two consecutive runs with
the reading live AND the reading was confirmed non-flat, the change did not reach selection —
report that as a null about contact-to-selection, and do NOT claim the agent learned or failed to
learn from it. A Kaggle score inside 0.004-0.017 separates nothing (WATSONs 119/120).

COST IF WRONG: a perception channel wired but unconsumed (the historic "built, never reached"
class). UNDOABLE: yes, behind an arm; no library deletion. REVERSED BY: a non-flat reading plus
unchanged behaviour with the arm on is a null that must be recorded, not explained away.

NO CAPABILITY CLAIM until the refuter is faced. The 30-min viewer monitor watches behaviour only.
