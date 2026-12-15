WATSON 154 — the loop step it is stuck at: PROMOTE, not MINT or SETTLE

QUESTION (effect terms): "everything downstream of be wrong fails to convert contact into
something the next action uses; the bottleneck is the selection half." Which step of
PERCEIVE · ROUTE · MINT · ACCEPT · SETTLE · PROMOTE is the break at, and what is the problem?
The method is the user's linked WATSON_Custom_GPT.md rule: "Show which step the question is stuck
at before trying to improve a step above it. A reading taken below the break is a reading of
nothing."

DOMAIN CENSUS:
  R: one explanation question; symmetry: a missing wire, a wrong target, or a correct price all fit
  the symptom; scale: the loop.
  domains (actors / currency / anchor):
    (a) bet -> press   the slot / the action / Fig 1
    (b) settle -> standing   the ground / paid / Fig 5, Fig 13
    (c) standing -> usable   composition / how it composes / Fig 13 :69-71
    (d) usable -> chosen   selection / the press / Fig 7
  order by dependency: (a) -> (b) -> (c) -> (d). Each link consumes what the one above produces.

TETHER (primary, verbatim; `docs/01-FOUNDATIONS/03-FIGURES_TEXT.md` line numbers):
  - Fig 3 :20 "Each link consumes what the one above produces" -> a press must consume the

    settled model or the chain is cut at that link.
  - Fig 13 :69-71 "AMENDMENT · settling is necessary for a term to be composed over, and it is not
    sufficient. / A term is settled when the ground pays for it. A term is usable when something
    can compose over it. Those are two conditions and this figure names one. / Whether a settled
    term can be composed over is a fact about how it composes, not about what it paid."
    -> SETTLE is not the problem; USABILITY (the step after it) is, and it does not follow from
    settling.
  - Fig 7 :35 "A room's agreement is variation, not a verdict. Selection between rooms is where
    the ground votes." -> selection is a separate mechanism that must read the ground's record.
  - Fig 1 :10 "one bet per object slot, every action" -> a press without a named slot is outside
    the per-slot loop the figure describes.
  - Fig 13 :42 "What is recorded only grows. What is reachable is derived, and it can fall."
    -> more settling alone cannot raise what is chosen.

WRITE-SITE FACTS (this session's counts, not impressions):
  - `conform/contact.py` on 12 ls20 cycles: 1 of 12 acted steps had a term feed the choice; exits
    system0 4, reflex 3, probe:3a 4, discriminate:goal 1; MC2 2112 resolutions, 0 matches.
  - `tether.py:32152` names a term only on goal/routine; `IFace.Realisation` is (action, coord).
  - `gamma.py:574` on retrieval order: "Orders retrieval only; settled is untouched."
  - `choose()` returns (action, by) only (`tether.py:21841`, `:31951`).
  Verdict: TRIANGULATED (Fig 13 + Fig 7 + Fig 1 + Fig 3).

WORLD (secondary, read):
  - Daw, Gershman, Seymour, Dayan & Dolan, Neuron 2011 (PMC3077926): model-based and model-free
    control coexist; the fitted model-free weight was a median 61% against model-based 39%, and
    striatal prediction error carried BOTH. Predicts: the press policy can be dominated by an
    automatic component that ignores the learned model. CORROBORATES the census (d) break.
  - Gillan et al., Cogn Affect Behav Neurosci 2015: "individual differences in model-based learning
    predicted the participants' subsequent sensitivity to outcome devaluation" -> knowing more is
    only useful if the controller reads it. CORROBORATES.
  - Voon et al. group, action-outcome knowledge dissociates from behaviour in OCD (PMC6374986):
    "patients showed intact explicit action-outcome knowledge ... their actions were dissociated
    from explicit action-outcome knowledge." -> the closest analogue: the knowledge is present and
    the behaviour does not use it. CORROBORATES.

VERDICT (from the figures): THE BREAK IS AT PROMOTE -- the handoff from SETTLE to the next
PERCEIVE/ROUTE. The bets are made and are accurate (93%), the ground pays some terms (5 settles),
but a settled term is not made USABLE, and selection is a separate mechanism that does not read the
standing record at all: retrieval order is explicitly kept independent of settledness
(`gamma.py:574`), and 11 of 12 presses are chosen by exits that hold no term (system0, reflex,
probe, draw). Figure 13 :70 states the two conditions: settled is the first, usable is the second,
and the build implements the first only.

  cost if wrong: the next build targets PROMOTE while the break is elsewhere; mitigated because
    the census is measured and each link's count is recorded, so a wrong target is visible.
  undoable: yes -- any change is behind an arm with an OFF identity row.
  reversed by: a measured case where a settled, retrievable term is in the selection path and the
    press still ignores it (then the break is (b), settle->standing, not (c)/(d)).

The problem in one sentence: the agent has knowledge and no controller that reads it -- the
habitual press policy and the learned record are two systems with no wire between them, which is
the same shape the human literature names as the knowledge-action dissociation.
