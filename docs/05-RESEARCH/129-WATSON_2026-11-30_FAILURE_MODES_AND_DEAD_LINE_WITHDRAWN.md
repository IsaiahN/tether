WATSON 129 — the dead line is WITHDRAWN, and the failure-mode catalogue

User (relaying Isaiah's standing doctrine), 2026-11-30: "oh that is foolishness undo it. that a failure mode even ouroboros has been guilty of and fixed before. go read ouroboros and then the tether 'commits' or docs to compile all the failure modes and why and how we combatted them."

Files read this session: the figure text (`C:\TETHER_RUNS\CLEANUP_2026-11-21\figtext.txt`), `CLAUDE.md`, `docs/05-RESEARCH/47/56/01/104/123/124/125/126/128`, `INDEX.md`, `git log` for tether and both Ouroboros repos, and the Ouroboros files quoted below. This is a compilation of the record, not new doctrine. WATSON 124 is kept as evidence and annotated here, not deleted.

> **ANNOTATION 2026-11-30 (WATSON 130):** this catalogue was built from working trees and one
> branch's history. The user corrected the scope — the literal repos, every branch, commit bodies
> and notes. WATSON 130 (`130-WATSON_2026-11-30_ALL_BRANCH_FAILURE_MODES.md`) is the all-branch
> record: it adds Isaiah's annotated seven with remedies, WATSON 22's seats' failure table,
> `DERIVATIONS_LOG.md` M1/M3/M6/M7/M8, and Ouroboros's declared dominant failure mode
> "INSTRUMENTS THAT LIE". Both repos were fetched from GitHub; neither has git notes. Keep this
> file as the record of what the narrower search saw.

===============================================================================
PART 0 — THE RULING: WATSON 124 IS WITHDRAWN
===============================================================================

WATSON 124 built a per-game, per-KIND residual series: after a window of flat residuals the
control KIND was declared `line_dead` (kind + trials + closure recorded), excluded from all
later picks for that game, and when all kinds were dead the agent emitted `skip`.

It fails on three independent counts, each from a source WATSON 124 did not read:

1. WRONG TARGET. Fig 5 :840-842 "a residual whose content is that a regularity the system holds is
   false owes a term, and the term it owes refuses another rather than explaining a gap ... What
   it removes is not a term but a term's standing to be composed over. Nothing leaves the library.
   What falls is the reach." Fig 5 :851-852 "a frame can refuse the right kind of thing and still
   aim the refusal at the outcome it did not want rather than at the belief it holds." The refusal
   is a relation BETWEEN TERMS. I aimed it at the actuator. That is the named failure verbatim.
2. A FILTER HANDING A VERDICT. Fig 9 :1075 "Use filters for the budget and witnesses for the
   verdict. Never let a filter hand you a verdict." Four flat readings is a budget filter; it is
   not a witness that a control can never work. Fig 13 :1056 "so keep every cut ranked and
   reversible" — `self.dead` was a permanent, unranked, irreversible set for the game.
3. GIVING UP WITHOUT RE-ENGAGING. WATSON 01 R-B "Refuse the ROUTE, not the intention ... The
   intention stays and asks for another route"; R-D "Give up at budget, and re-engage ... the next
   intention is taken up"; case 10 "Carry refusals as context-scoped, never as global truths."
   WATSON 124 refused the limb globally and `skip`ped instead of taking up another intention.

AND THE CORRECT MECHANISM WAS ALREADY IN THE FILE. `kaggle/gga_adapter.py` lines 286-290 (before
and after WATSON 124): "a key that never moved anything after several trials is set aside, not
deleted (Fig 6)" — a reversible ranking choice that re-engages. WATSON 124 added a permanent
verdict ON TOP of it. This is WATSON 47's own lesson repeated: *the 53-min number is a stale record
that WATSON 47 almost caused us to "fix" with a mechanism that exists.*

GROUND (WATSON 128): v9 (without dead line) 0.017 → v10 (with dead line) 0.004. This is not a
causal attribution — one pooled scalar over stochastic games, no per-game denominator, no repeats
(WATSONs 119/120) — but it is exactly the refuter pre-registered in WATSON 125, and it fired.

FIGURE CENSUS: Fig 1 per-slot residual A · Fig 2 ground decides A · Fig 3 link order A · Fig 4
methods cross A · Fig 5 amendment: refusal is between TERMS, wrong-target named A (bearing) ·
Fig 6 decay/head start A · Fig 8 underivable vs unreachable A · Fig 9 split / filters-not-verdicts /
sealed room A (bearing) · Fig 10 ground reachable A · Fig 11 contact A · Fig 12 two currencies A ·
Fig 13 ranked reversible cuts / unreachable-is-a-verdict A (bearing). Strained: none.

===============================================================================
PART 1 — THE SAME FAILURE IN OUROBOROS (verbatim, with source)
===============================================================================

OUROBOROS-REDUX `docs/PREREG_the_quit_rule.md`:
  :19 "24 of 25 agent runs self-terminate at the §XIX earned-reset gate. Random cannot quit, so it
       plays 6.5× longer."
  :42 "THE QUIT RULE IS COSTING MORE LEVELS THAN THE COMPOSER HAS EVER GAINED. ... Thirteen builds
       aimed at the composer while the metric was being held down by a stopping rule."
  :85-87 "The quit rule costs exactly ONE level — `sp80`, 0 → 1, the only per-game change in the
       entire roster."
  :52-58 Isaiah: "resets arent supposed to be allowed. the agent is too stupid ... to use them" →
       "A proctor's job here is to price the constraint, not to lift it."
  → COMBAT: a flagged `--free-resets` control arm and a pre-registered falsifier; no code change
    to the rule. Measured, not assumed: the cost was one level, and `r11l` stayed 0 under free
    resets (`AUTOPILOT`-independent, `PREREG_the_quit_rule.md:119-123`).

OUROBOROS `docs/carryover/AUTOPILOT_LOG.md`:
  :1249-1265 "the market abstained on every step, permanently ... The memory-less design had
       implicit re-trial via per-episode reset; persistence removed it and nothing replaced it."
       Fix: "make abstention non-absorbing via decay/windowing/epsilon re-trial."
  :3691-3700 "Beat 43 I fixed 'the deliberative policy can never earn.' Beat 45 I find 'the
       deliberative policy can never stop trying.' Same mechanism, opposite failure — and this one
       silently inverts Isaiah's directive on 6 of 25 games." Fix: repair the RECORDING path.
  :70-73 `PREREG_load_negative_knowledge.md`: "THE FALSIFIER ... 'THE AGENT NOW REMEMBERS 96 DEAD
       CELLS AND STILL CLICKS THEM' ... Loading knowledge that does not reach behaviour is this
       project's signature failure"; :90-94 "A loaded 'inert' record that is wrong is worse than no
       record ... observation_count of 1–3: that is thin evidence to declare a cell dead forever."

OUROBOROS-REDUX `src/newhorse/falsified_ledger.py` — the CANONICAL combat:
  :11-14 EXPRESS-BEFORE-JUDGE: "a refutation is recorded ONLY after the hypothesis actually RAN a
       trial ... 'I failed to do X' must never be coded as 'X is inert.'"
  :16-17 "WEIGHTED, not binary: repeated failures accumulate weight; the consumer can DE-PRIORITISE
       (soft), never hard-ban."
  :19-23 "DEFEASIBLE ... DECAY over a logical clock ... decisive new surprise REOPENS a refuted
       hypothesis."
  :39-43 CYTOKINE STORM: "over-rejection -> the agent can de-prioritise everything and freeze.
       GUARDED: decay bleeds weight over the logical clock, and bias saturates below 1 so
       exploration is never fully suppressed."
  :118-133 `record(...)`, `trial_ran` False → NON-TRIAL recorded as nothing; `made_progress` True →
       rejection CLEARED: "a failure to act is not evidence of inertness."

OUROBOROS-REDUX `BUILD_PLAN.md:88-92` — "the marginal-value GIVING-UP rule ... guarded by the
  falsified-ledger express-before-judge principle (**inert is a verdict EARNED by trials, never
  assumed from too few**)." Fix: re-probe from a DIFFERENT cursor cell, `probe_limit=6`, "give up
  on an action only after that." Live: "tu93: re-probe fires 6× and DISCOVERS A2 moves vertically
  (0,6) — a mover the old partial-map agent (which wrote A2 off after 2 tries) missed entirely."

`src/newhorse/goal.py:87-93` PROGRESS-GATING: "a goal actively being approached must not be
  abandoned mid-approach ... which is exactly what made the agent drop tu93's landmark 2 cells
  short and abandon m0r0's ALL(5) before the last markers were collected."

`docs/ouroboros_redux_project_docs/.../RULE_0.8_RENDER_ls20_L1_explore_collapse.md:3-5` — Isaiah,
  verbatim: "the reasoning looked solid, but then it gave up on that whole path ... then just
  boogies down the middle, gives up and oscillates."

`docs/delta/sk48.md:131-134` — "One trial, wrong sign, abandoned for the next 4859 frames."
`docs/delta/lp85.md:96-99` — "commitment to the opposite control for the entire remaining budget,
  exhaustion, death, reset — and then the level falls in one unbroken run of presses on the
  control it had abandoned."
`docs/cn04.md:116-118` — "That it has abandoned a whole action class."

TETHER `docs/04-PLANS_AHEAD/03-MULTI_AGENT/E7_multiple_instances_technical.md:135` (cross-repo,
  same doctrine): "**Without decay, a refusal is permanent by construction, which is the paralysis
  Isaiah built decay to prevent.**" :114 "an option you avoid is never retried, so no new evidence
  can ever arrive (the hot stove effect, Denrell & March 2001)."

OUROBOROS-REDUX `record/log/PORT_LOG.md:3895-3896` (the `considered_dead` moves): "a false 'dead'
  costs the agent's behaviour, a false 'live' costs a module left in the tree." :3442 "A RE-EXPORT
  IS NOT A MENTION — IT IS A STATIC IMPORT THAT RUNS." :3226 "Stability is not death."
  The `considered_dead` directory itself is the SEAT's classification, not an agent mechanism, and
  four of 142 files "came straight back" when their removal broke entrypoints (`e52ee32`).

SUMMARY OF THE OUROBOROS VERDICT: giving up is not one failure but a family — premature quit,
absorbing abstention, self-sealing avoidance, wrong-sign single-trial abandonment, abandoned action
class, paralysis by over-rejection. Every fix has the same shape: make the refusal EARNED by a real
trial, WEIGHTED not binary, DECAYING, DEFEASIBLE by new evidence, CONTEXT-SCOPED, and paired with
re-engagement. WATSON 124 had none of those five properties.

===============================================================================
PART 2 — THE FAILURE-MODE CATALOGUE (why / how combatted)
===============================================================================

A. MISDIRECTED EFFORT — working on the wrong object
----------------------------------------------------
A1 "Tries to solve the problem instead of the pipeline. Gets in the weeds." (CLAUDE.md, known
   failure mode 1). WHY: it spends the deadline on one case instead of capability. COMBAT: the
   ground-focus seat (L1 agent / L2 record / L3 record-of-record) wired to commit-msg, with a
   declared `STALL` and a per-turn streak surfaced by `conform/focus.py --streak`.
A2 Isaiah's definition of that drift: "TESTING, PLAYING/TESTING ARC GAMES, CHASING METRICS"
   (2026-09-24). WHY: the test before starting anything — "does this CHANGE WHAT THE AGENT CAN DO?"
   COMBAT: the four-step discipline; the public set is easy on purpose and no conclusion passes it.
A3 Analysis paralysis, 53-minute step / 43,102 tied conditions (WATSON 47). WHY: Fig 12 :125-126
   two currencies — search prices bits and never the ACTIONS needed to settle. COMBAT: `_THINK_OR_ACT`
   and `_THINK_CHOOSER` gates, action-cost reading, marginal-yield stop, one-pass matching,
   cuts ranked/reversible; deadline is only the outer safety net. Measured: longest `step_mint`
   59.7 s on the proving run, `think_choice` 900 rows — reached, not merely built.
A4 "Hangs on one question for 50 of 60 minutes" (the user's witness for WATSON 124). WHY: a
   deadline consumed by a line already declared dead. COMBAT: NOT a permanent refusal — see Part 0
   and §C below. The correct reading is satisficing on marginal yield, not a verdict.

B. FALSE READINGS — a number wearing the costume of a ground reading
---------------------------------------------------------------------
B1 Proxy metrics. "A PROXY IS A NUMBER PRETENDING TO BE A SHAPE" (Isaiah 2026-09-25): produced by
   an instrument WE built, over a population WE chose, in a world WE pointed it at — three supplied
   meanings. WHY: it is our construction wearing the ground's costume. COMBAT: only the ground
   counts; every evidence statement names world, population and arm state (`instruments.Attribution.arms()`).
B2 "ACCURATE, WRONG TARGET / RIGHT TARGET, INACCURATE" — `COMPOSE 0, RUN 0` was correct and meant
   nothing (`F375`, four instances in one day). COMBAT: read the denominator, not the number.
B3 "A MEASUREMENT THAT CAN ONLY AGREE WITH YOU IS NOT EVIDENCE" (`B17`). WHY: a confirmation that
   printed the predicted pattern was theatre; the hypothesis was wrong. COMBAT: pre-register the
   REFUTER, not just the prediction (WATSON 125 did this, and it fired in WATSON 128).
B4 Denominator from another call site (`F359`: 7 calls vs 144,961 from a different site). COMBAT:
   "the denominator obeys go-to-the-write-site too — take it from the same site as the numerator."
B5 "Read the object after the run, never the row" — `_read_books` writes at the top of its step,
   so every books row LAGS by a cycle and was quoted as a total. COMBAT: grep for every place that
   says a quantity does not exist when a build makes it exist (stale-by-success).
B6 "A grep's count is not evidence until you have read what it matched." WHY: wrong population
   (`.venv`), polarity (`F40`), word boundaries (`traction` ⊂ `subtraction`, `I24`). COMBAT:
   term census across all figures first; completeness check with denominator.
B7 "No claim about a row without reading the whole row" — `sk48` seed 0 was a DEAD WINDOW while
   `1648s` sat in the runtime column of the same row. COMBAT: quote every column before classifying.
B8 NUMBER IS NOT SIGNAL (WATSONs 119/120): one pooled scalar over stochastic games, no per-game
   denominator, no repeats, host-stated run-to-run band 0.001–0.01. COMBAT: per game, never pooled;
   no causal attribution from v7/v8/v9/v10's 0.004–0.017 band.

C. PREMATURE CLOSURE AND SELF-SEALING REFUSAL — OUR FAILURE
------------------------------------------------------------
C1 Wrong target: refuse the belief/term/ROUTE, never the actuator or the outcome (Fig 5 :851-852,
   WATSON 01 R-B). WATSON 124 refused the control kind globally. COMBAT: context-scoped refusals;
   keep the intention; re-engage (R-D); HTN RETURN (`606f96a2`) holds a refused parent again when
   its repair subtask arrives.
C2 Filter handing a verdict (Fig 9 :1075). COMBAT: filters rank; witnesses decide; abstention
   counts only when it names the closure searched (Fig 13, `02-LIBRARY_RETRIEVAL.md:1331`).
C3 Irreversible cut (Fig 13 :1056). COMBAT: ranked and reversible; a cut is not a deletion.
C4 Permanent refusal / hot stove (`E7:135`). COMBAT: decay, epsilon re-trial, surprise-driven
   reopening (`falsified_ledger.py:19-23,145-159`); weight ∈ [0,1), soft de-prioritisation never a ban.
C5 Express-before-judge (`falsified_ledger.py:11-14`): "I failed to do X" ≠ "X is inert"; a blocked
   or never-reached trial records nothing; a failure to act is not evidence of inertness.
C6 Single wrong-sign trial abandoned (`sk48.md`, 1 trial → 4859 frames). COMBAT: `probe_limit=6`
   from a DIFFERENT cursor cell, progress-gated stall clock (`goal.py:87-93`).
C7 Quit rule costing levels (`PREREG_the_quit_rule.md`). COMBAT: price the constraint with a
   flagged control arm; do not lift it by decree.
C8 Absorbing abstention (`AUTOPILOT_LOG.md:1249-1265`). COMBAT: make abstention non-absorbing;
   measure it rather than infer it.
C9 Cytokine storm / over-rejection paralysis (`falsified_ledger.py:39-43`). COMBAT: decay + bounded
   bias so exploration is never fully suppressed.
C10 Premature convergence / collapse to oscillation (`exploration.py:1-13`, `RULE_0.8 ls20`).
    COMBAT: anti-collapse coverage metric (fraction of action set tried), attempt-outcome memory.
C11 Survivorship brake / one-game fit — "ten rounds of confident narrowing on raw score ... feels
    exactly like convergence" (`OUROBOROS_CONSTITUTION_v8.md:532`); "a fix that helps one game is an
    answer wearing a fix's clothes" (`THE_TERMINAL_CONDITION.md:57`). COMBAT: game-independent
    rules; per-game measurement; never fit to one board.
C12 "do not 'fix' the agent into dropping convictions on MUTE" (`PROCTOR_OPERATING_DOCTRINE.md:27-28`).
    WHY: a conviction held through silence is right when the conviction is right. COMBAT: judge
    WHETHER the conviction is right; do not install a blanket abandonment rule. (This is the
    general form of the WATSON 124 mistake.)

D. SILENT MECHANISMS — built, green, and doing nothing
------------------------------------------------------
D1 "Is it ACTUALLY reached?" — `sensors_heavy` 142 lines never imported; `operand_term` declared,
   priced, rendered, ZERO producers; `inside` admitted and never constructed; `condition.py` with
   its own SEAT and no importer on the agent path. WHY: an unreached mechanism abstains and looks
   identical to one with nothing to say. COMBAT: F346 step a live agent and read `sys.modules`;
   spy CALLS separately from RESOLUTIONS with a denominator ("executes is not has occasions").
D2 "The site that reads like the producer is not the site that runs" — `_reach` had zero calls
   while `_operand_fits` fired 850,833 times. COMBAT: count that a site EXECUTES before building
   into it, with a denominator from the same site.
D3 The seven places a checker goes silent (`conform/lint.py` docstring): fixtures before changes;
   witness the boundary not the decision; exemptions as data not logic; reintroduce the defect
   never disable the check; a repair can break the layer above; a metric whose denominator the
   mechanism changes; assume it is already specified and go look.
D4 A green light that cannot turn red — "a guard whose failure path is never exercised is
   indistinguishable from one that cannot fail." COMBAT: exercise the failure path.
D5 No arm's readings generalised until it executed on both harnesses — `ReplayTape` lists vs
   `arcengine` numpy arrays crashed one harness only. COMBAT: three-second live smoke run before
   reporting; label TAPE-ONLY otherwise.
D6 "Loading knowledge that does not reach behaviour is this project's signature failure"
   (`PREREG_load_negative_knowledge.md:70-73`). COMBAT: instrument consumption, not just storage.

E. BOUNDARY VIOLATIONS — capability bought by spending the answer
-----------------------------------------------------------------
E1 "Never encode the answer. The one unforgivable failure." COMBAT: the test — does this hand the
   agent an ANSWER or a MEANS? A means is inheritance; an answer is the agent's work.
E2 "A hardcoded procedure that pre-answers a question the agent should ask is a FAULT, even when
   correct." COMBAT: repair the pipeline so the agent can form the hypothesis and read the result.
E3 No pooling across games; the skill map is a reading, never an input. COMBAT: take it from the
   ledger afterwards; the moment it is available beforehand the mechanism has its answer.
E4 One Γ, one registry. COMBAT: a double-loaded module is a reinvention no grep can see.
E5 Corpus edit boundary — repair WORKING files at source; annotate CORPUS externally. WHY: editing
   the corpus spends its derivational independence, and reverting cannot undo the property.
   COMBAT: path-qualified table; record the defect in INDEX.

F. RECORD INTEGRITY — the past quietly rewritten
------------------------------------------------
F1 Corrections go into the generator, never into the paste. COMBAT: regenerate-and-publish must
   not revert content a reader has seen.
F2 `A6i`: two legitimate quantities under one name (`molecule`, `DIRECTED`, `BUDGET`, `PRIOR`).
   COMBAT: check the name in both places before pinning a shape; when editing a row, write its
   summary from the DEFINITION, not from the work just done.
F3 "Assume it is already specified, and go look" — nine times the corpus had already named the
   instrument. COMBAT: trigger — before writing a causal explanation, grep the record for that
   mechanism's identifier; scope = docs + seats + modules already on the import graph.
F4 A repaired row is annotated, never removed. COMBAT: keep WATSON 124 and annotate it here.
F5 An A/B is one script with one flag. COMBAT: two programs written at different times differ in
   every way nobody wrote down.
F6 Stale-by-success: a build makes another component's text false. COMBAT: grep the quantity's name
   for every place that says it does not exist.
F7 "Familiarity actively suppresses go look" — citing a file feels like evidence of having read it.
   COMBAT: no state records how completely a file was read; treat "I have read this" as a memory
   of an act, not a checkable claim.

===============================================================================
PART 3 — THE UNDO (verified)
===============================================================================

Removed from `kaggle/gga_adapter.py`: `_DEAD_LINE`, `_DEAD_WINDOW`, `line_series`, `self.dead`,
the `line_dead` receipt block, and the all-dead `skip` branch. Removed
`tests/test_dead_line_is_a_verdict_then_skip` from `tests/test_gga_adapter.py`. Both files are now
byte-identical to `deb698c6^` (the pre-dead-line commit) except for a two-line withdrawal marker
at the flag site. 10/10 adapter tests pass; ruff clean. WATSON 124 retained as evidence.

The v10 submission (59120241, 0.004) stands in the ground record — a submission is a measurement,
not a code state, and is never rewritten. No new submission is made from this change: the daily
allowance and finalist rule are untouched, and the finalist remains v8 (59102458).

WHAT WOULD REVERSE THIS RULING: a measured case where a context-scoped, decaying, defeasible
de-prioritisation (falsified-ledger shape) reaches the ground and a flat-count hard refusal does
not — or a figure line that names an actuator-level permanent verdict as the refusal's target.
Nothing in the current record provides either.
