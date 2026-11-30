WATSON 130 — the failure modes from the LITERAL repos, every branch

USER, 2026-11-30: "when i said to check ouroboros and tether, i meant check the literal repos for the agent code and how i functioned, these are failure modes that were already documented heavily throughout the construction that you can compile so that you do not repeat. https://github.com/IsaiahN/Ouroboros (you will need to get the commit from every branch and read any notes) and then do the same for https://github.com/IsaiahN/tether"

SCOPE (done, not assumed):
  - Both remotes fetched with `+refs/heads/*:refs/remotes/origin/* --prune`.
  - Ouroboros: 10 remote branches + 3 local, 857 commits across `--all`.
  - tether: 4 remote branches + 4 local, 3,174 commits across `--all`.
  - GIT NOTES: none in either repo. `git ls-remote origin 'refs/notes/*'` empty; `git notes list` empty.
    There are no note objects to read — the "notes" are the commit BODIES and the docs on each branch.
  - Method: `git log --all --format='%H %D%n%s%n%b'` grepped for failure-mode language, then
    `git grep -n -i` at every branch tip, then the source files quoted below opened and read.

This ANNOTATES WATSON 129. It does not replace it: 129 is the working-tree catalogue that the
user corrected; 130 is the all-branch record the correction asked for.

===============================================================================
PART 1 — WHY 129 WAS INSUFFICIENT
===============================================================================

WATSON 129 compiled from working trees plus one branch's history. It got the ruling right (the
dead line is a failure mode) but it MISSED the sources that make the rule operational:

  - Isaiah's ANNOTATED seven failure modes, each with a remedy, at
    `docs/01-FOUNDATIONS/02-THE_ALIGNMENT.md:208-217` — present on all four origin tips, absent
    from `core`.
  - WATSON 22's table "THE SEATS' OWN FAILURE MODES" — failure / figure line broken / countermeasure,
    `docs/05-RESEARCH/22-WATSON_2026-11-08_HOW_THE_SEATS_REASON.md:189-199`.
  - `claude/DERIVATIONS_LOG.md` M1/M3/M6/M7/M8 — carried methods, all full branches.
  - Ouroboros's declared DOMINANT failure mode: "INSTRUMENTS THAT LIE" — absent from the branch
    I happened to read in the first pass (`v4-economies-of-thought` has it, but the 10-branch
    doctrine is in `Ouroboros-v2`/`v3`).
  - The local branch state: local `development` is **44 commits ahead, 0 behind** `origin/development`.
    WATSONs 98–130 and the whole GARC episode are LOCAL ONLY. Nothing was pushed.

FIGURE CENSUS: Fig 1 per-slot A · Fig 2 ground decides / two frames one pool A · Fig 5 refusal
between terms A · Fig 6 decay A · Fig 8 independence A · Fig 9 split / filters-not-verdicts /
sealed room A · Fig 10 ground reachable A · Fig 11 contact / two silent failure modes A ·
Fig 12 two currencies A · Fig 13 ranked reversible cuts A. Strained: none. The figures decide;
the repos are the record of where the seat departed from them, not an outside authority.

===============================================================================
PART 2 — OUROBOROS, ALL BRANCHES: THE FAILURE MODES AND THEIR COMBAT
===============================================================================

O1. INSTRUMENTS THAT LIE — THE DECLARED DOMINANT FAILURE
`40baceb2e00791d7dfe677cc2d97056acc134e93`, branch `v4-economies-of-thought`:
  "This project's dominant failure mode is not broken agent code, it is INSTRUMENTS THAT LIE --
   six in one Redux session, five more on this branch in five beats:"
  The five enumerated there, verbatim:
   1. "slot_census reported 'the registry moved' on a registry that had not moved (matched
      ast.Assign; the declaration is an ast.AnnAssign)"
   2. "slot_census CRASHED WHILE PRINTING ITS OWN CAVEAT on a cp1252 console -- the table printed,
      the qualification bounding every number in it did not"
   3. "slot_census's first blind-spot count was 11,099 and meant nothing"
   4. "a bad escape made the injected sitecustomize an invalid literal, so Python SKIPPED it and
      ran the agent with NO PROBE AND NO SEED -- the run looked entirely normal and the only
      symptom was a missing output file"
   5. "a control arm built with `git stash push` on an ALREADY-COMMITTED file stashed nothing, so
      both arms ran with the fix and returned byte-identical results that could have been
      published as 'the change has no effect'"
  `1bc2bba2c9a69041006999f6e70e9e6bfa6841f9`: "A number reported from a file that did not
   execute is exactly the failure mode these tools exist to catch"
  `99d6dc0b9165f37ed0bb31c7c0de901badfefc29`: "An instrument that can fail silently is worse than
   no instrument, and this one nearly produced an unseeded run labelled hermetic."
  `711188f3249449bd9a27fe1846362041348207a4`: "The result is entailed by the premise. Recorded
   because a test that looks discriminating and is not is the most expensive kind."
  `cd7237c0c9c6c1e36275c4b18d01f73c36ba1fff`: "Seven published numbers [...] They measured my
   mask, not the games."
  `v4-economies-of-thought:docs/carryover/SYNTHESIS_28_BEATS.md:84`: "Twelve instrument defects
   and retractions in 28 beats. ... every one was caught by a check, and several by checks built
   after an earlier miss."
  COMBAT: a gate wired to the instruments, a "NO PROBE FILE" guard that refuses to report a zero,
  and re-derivation of every inherited number. The standing rule: an instrument must be shown to
  have EXECUTED before its reading is quoted.

O2. PRODUCERS WITHOUT CONSUMERS / DEAD WIRING
  `5f96e2142c3de234de56321a43f3381d02977bb2`: "THIS ARCHITECTURE RELIABLY BUILDS PRODUCERS AND
   UNRELIABLY WIRES CONSUMERS." Fifth instance on that branch: "the posed relation in Redux,
   has_goal's four gated branches, the planner behind its deadlock, the goal cells that never
   intersect the learned model, and now the remembered map." "A CONSUMER FOR KNOWLEDGE THAT
   ARRIVES TOO LATE TO ACT ON IS ANOTHER PRODUCER."
  `4c78e7b3092c9d0522554ce85e349d10af3ffcb0`: "IT SAVES 'I TRIED HERE AND NOTHING HAPPENED' AND
   REFUSES TO LOAD IT" — "Loading knowledge that never reaches behaviour is this project's
   signature failure and has already happened four times on this branch."
  `fe4a5e4858295646b92145cd408ec1e068bcf843`: "Opening the execute gate would let the agent call
   a function that returns [] -- it would change nothing, and a build to open it would have been
   fifteen-builds-of-Redux all over again: work spent on a path that cannot produce an effect."
  `origin/Ouroboros-v3:architecture/ORPHANED_SYSTEMS_AUDIT.md:1-15`: "~25 context keys read by
   rungs but never set by anyone"; "131 database tables defined in schema but never written to".
  COMBAT: read the consumer, not the producer; count CALLS separately from RESOLUTIONS; refuse
  to build a mechanism whose consumer is proven dead (`9d07f2a7`: "Per the pre-registered rule,
  transplant 3 does not build").

O3. GIVING UP / OVER-REJECTION / PERMANENT ABSTENTION — OUR FAILURE
  `d11ae35f3ba3bcd54b8521caf22e7292b5ee319b` — present on ALL 10 branches: "Pariah System
   Analysis Paralysis Fix".
  `20ecef1c0547f6f3cfc2da6608e548c83fa85c9f` — all 10 branches: "Agent Oscillation & False
   Pariah Investigation".
  `35c093fdc6d3f0d88ba5edab72b1d802109b1b0e` — all 10: "Adjust sequence deactivation threshold
   from 3 to 7 failures to reduce false positives from frame corruption".
  `ccb91762dfbc8e9e52e0e44eacc1044a4015993a` (v3/v4/competition): "abstain after repeated
   no-change" — "_should_abstain(): returns empty RungResult after 5+ consecutive no-change at
   same spot ... prevents the rung from monopolizing FT09 by clicking (36,36) endlessly".
  `e52ecf39bd21a1b8ffa97894cdfaa9b2f0296fb6` (competition): "Fix is_novel_game permanent death:
   changed filter from attempts==1 to attempts<=3 so the 50%-weighted novel sub-component stays
   alive beyond the very first encounter with each game."
  `ef91a17669f528465b7d4f8f7623ef66e460105d`: "the market abstained permanently, the beat-68
   degenerate monopoly inherited [...] The memory-less design had implicit re-trial via
   per-episode reset; persistence removed it and nothing replaced it."
  `99a809d88f381e092ca9ac36f0f7c7e25d290e59`: "Beat 43 I fixed 'the deliberative policy can
   never earn'. Beat 45 I find 'the deliberative policy can never stop trying'. Same mechanism,
   opposite failure -- and this one SILENTLY INVERTS ISAIAH'S DIRECTIVE on 6 of 25 games."
  `origin/Ouroboros-v3:manual_tools/analysis/pariah_validator.py:6-40`: "A false pariah is as
   dangerous as a prestige parasite - it blocks network progress by penalizing actions that are
   actually ESSENTIAL for winning."
  `origin/Ouroboros-v3:engines/social/pariah_manager.py:37`: "They have toxicity that decays over
   time to prevent analysis paralysis"; `:596-631` `_detect_network_paralysis`; `:583`
   "final_tolerance = min(0.95, base_tolerance + paralysis_boost)" — the cap leaves caution.
  `origin/Ouroboros-v2:architecture/action_decision_audit.md:129,291-294`: "With 125 death
   patterns recorded, agents are blocking too many actions too early. The 0.6 threshold creates
   'analysis paralysis' - agents can't move because everywhere looks dangerous"; recommendation
   "When stuck at frontier level for 500+ actions with no score change: 1. Disable death
   avoidance temporarily 2. Force random exploration 3. Record all outcomes (even deaths)
   4. Learn from the deaths, then re-enable avoidance".
  `origin/Ouroboros-v2:architecture/hardcoded_limits_audit.md:122,265,273`: "Quick deactivation
   after 3 failures - Too aggressive, may kill good sequences"; "Pattern abandonment after 10
   uses - May abandon working patterns".
  COMBAT (the invariant, across every branch): DECAY instead of a permanent ban; minimum attempts
  and minimum deaths before blocking; a false-pariah validator that deactivates a warning proven
  wrong by wins; role tolerance plus a network-paralysis boost that is explicitly CAPPED; a
  re-entry condition pre-registered with the falsifier. WATSON 124 had none of these.

O4. FALSIFIER THAT NEVER BINDS, OVERRIDDEN FALSIFIER, REVERTED BUILD
  `b7f1e856a75ad96713f3a8bbe11e822b946d6ebd`: "A THRESHOLD THAT ONLY BINDS WHEN IT IS CONVENIENT
   IS NOT A THRESHOLD."
  `48e71f854220d2d0f39629d28a1c4e93d18e6fa2`: "THEN MY OWN FALSIFIER FIRED. I pre-registered
   that if the counter no longer fires anywhere, the breaker was deleted rather than corrected,
   and to revert. It now fires nowhere. I did not revert, and I am recording why so it can be
   overruled." — the override was then written into the gate.
  `018c8dcee7d754013d296411b85ca163ab49f872`: "The rule was measuring the wrong thing and got
   the right answer on 200 databases by luck." "The test was rewritten rather than deleted,
   because deleting it leaves the next reader to try the identical fix."
  `61c0377fc1c13b45cb1811b0bb41ff51a95955f7`: "The observable was right; the diagnosis was
   wrong." "I read a flag name and did not check it."
  `919498c4210aed6c5d0e34e9d3b526bffed148c0`: "Beat 65's premise was false, so its falsification
   of beat 53 is WITHDRAWN. The rule predicted ft09 correctly all along."
  `6ddf3420e95dd9ff37f5cdfd862b1c78c14307cc`: "Both build falsifiers had passed honestly; only
   the lifecycle could catch this -- the second time that has been true. The lifecycle-falsifier
   law has paid for itself twice."
  COMBAT: pre-register the falsifier AND the re-entry condition; document every override with the
   mechanism read; revert on the letter; never delete a test that failed (rewrite it).

O5. SAMPLE SIZE / WRONG POPULATION / FITTING TO THE ANSWERS
  `6a9ad2548036e6f6dacd95963f7ae59e2d3e48f5`: "Beat 57 ranked these 'above 17 of 20' using the
   agent's seed-1 draw alone, and seed 1 sits at the TOP of the agent's own range on su15. I
   compared a lucky agent draw against a full random distribution"
  `0cade673a767113a2e6a098d8f5946bfa158c4b5`: "beat 56's grid arm used FIVE seeds. Over twenty,
   ft09 grid-random spans 8.7-14.7% with a 6.0-point spread, so its 18.0% was a tail draw."
  `5edfce0911eb9bd666f4c4b181929081c17775f9`: "A Jaccard index over a two-element set is not a
   measurement." "Every revision downward, each from adding a control rather than from new data."
  `4231cdddc8900182f76d1147429e1656d3655778`: "THE LAW 0 HAZARD, NAMED BEFORE THE MEASUREMENT.
   I scored candidate selection rules against the solution replays. If I search many rules and
   keep the winner, I have FITTED TO THE ANSWERS by the back door -- a per-game patch wearing a
   general rule's clothes."
  `2d6929664200e4124b908def0c9ac492c2099377`: "THAT THRESHOLD CAME FROM REDUX, a different
   codebase with a different harness, and applying it to v4 is the cross-harness comparison I
   have caught all session. THE FALSIFIER NEITHER FIRES NOR PASSES; IT WAS UNANSWERABLE AS WRITTEN."
  COMBAT: state the population and the harness; check the panel can show the alternative before
   reading a null; never select a rule against the answers; per game, never pooled.

O6. OSCILLATION / MONOPOLY / BLIND COMMIT
  `68243c6a5ee357a1f2085a3a19ba9570c84b56d6`: "THE MONOPOLY IS NOT A CHOICE: remove the favourite
   and another takes the same share" — "A policy that collapses onto one arbitrary action until
   a repetition breaker jolts it, then collapses again, has no room to express a preference".
  `c991994f0f817f1070a961060fde0fd3697755a2`: "Prevents 98% monopoly by decaying to floor after
   ~20 evals".
  `ac8ea8cb569f2a3d6a132dad6cd34952c28f5020`: "blind-commit stagnation ... Old formula
   (block*4+phase) caused up+down cancellation -- player never left start area."
  COMBAT: decay to a floor, repetition breaker on what the AGENT chose, explicit exploration
   coverage ("fraction of the action set that has been tried at least once").

O7. THE SEAT'S OWN LAW-0 BREACH
  `40baceb2` again: "IT FOUND A REAL LAW 0 VIOLATION IMMEDIATELY, AND THE VIOLATION WAS MINE.
   tools/verify/divergence.py ... had the solution-replay directory HARD-CODED AS AN ABSOLUTE PATH
   AND COMMITTED TO THIS BRANCH. Committing the location of the answers is a smaller version of
   committing the answers."
  `13f825e86457bb712e9acf3409cc80ce51e3075c`: "MY GUARD WAS DEFEATED IN ONE BEAT" — "a duplicate
   check goes quiet exactly when the swap completes".
  COMBAT: the boundary is checked at write time, not trusted because the guard exists.

===============================================================================
PART 3 — TETHER, ALL BRANCHES: HOW THE SEAT FUNCTIONS AND WHERE IT FAILED
===============================================================================

T1. ISAIAH'S ANNOTATED SEVEN — `docs/01-FOUNDATIONS/02-THE_ALIGNMENT.md:208-217`, on all four
origin tips and all local branches except `core` (where only the bare list is tracked in CLAUDE.md:103):
  1. "Tries to solve the game instead of the reasoning-pipeline issue. Gets in the weeds."
  2. "Jumps to conclusions. Remedy: know how the games work — hold it in persistent proctor memory."
  3. "Compacts and forgets the rules, the mechanics, the guidelines. A genuine hangup, not a
     character flaw — it requires a separate persistent memory space for Claude (`PROCTOR_MEMORY.md`)."
  4. "Invents metrics and magic numbers. Only `levels_completed` is real."
  5. "Over-tests and over-probes with self-generated tests that teach nothing."
  6. "Writes long comments performing rigour into a codebase nobody reads."
  7. "Encodes the answer when handed the mechanics — the one unforgivable one."
  COMBAT: persistent memory; the ground as the only metric; the focus seat; the answer/means test.

T2. THE SEATS' OWN FAILURE MODES — WATSON 22, `:189-199` (all full branches):
  | "Doesn't pay the clock: more tests look free" → Fig 12 :126-127 → "Every plan states both
    currencies: what it would tell us (DECIDES) and its HOURS. Never summed."
  | "Treats what it can see as all there is (WYSIATI)" → Fig 9 :44 / Fig 6 :27 → "Denominator and
    source on every count; open the source; 'not found' is reported as not found, never as absent."
  | "Training habits leak in (sort by name, seed it, demand identity)" → Fig 2 :34 / Fig 10 :51 →
    "When a default appears, ask whose default it is: a programmer's, or the agent's umwelt."
  | "Tidies things into categories" → Fig 9 :41 → Move 9.
  | "No body to run the animal test from" → Fig 4 :20 → Isaiah supplies the lived reading.
  | "Accepts the problem as posed" → Fig 9 :53 → "the decision it serves, and whether the problem
    should exist."
  | "Reviewer and seat agree, and treat that as confirmation" → Fig 8 :48-49 / Fig 2 :40 →
    "Seat agreement is one evidence pool. The reviewer adds an independent reading ..."
  And `:230`: "**Reversed by:** the header growing into the 'analysis paralysis' Isaiah warned
  about. If posts slow down without the rejected tests going down, cut it to DECIDES and HOURS only."

T3. CARRIED METHODS — `claude/DERIVATIONS_LOG.md` (all full branches), verbatim:
  M1: "a map entry saying a thing does not exist is worse than one saying it is unfinished — the
      first closes the question."
  M3: "before adding the consumer/realisation, grep the ledgers for the producer. Zero formation
      sites and zero ledger mentions = a solution looking for a problem"
  M6: "Correct abstention is a result, not a gap ... If every refused plan has reach 1, the bargain
      is right ... and the fix is to change the habitat, not the threshold."
  M7: "these sources go stale independently; check in this order — the repair commit in git, the
      live module values (not `os.environ`), the reader at the write site, then the ledger."
  M8: "Never ask the anchor for a ruling the figures decide ... 'Needing a human RLHF ruling' is
      the signal I stopped deriving too early — the seat's own failure mode."

T4. THE DRIFT SEAT — `conform/focus.py:12-15`: "the drift that removed the last agent was
  accumulation away from L1: never invisible, just never counted"; `:75-84` "streak counts
  CONSECUTIVE off-agent commits, so an ALTERNATING pattern is invisible to it by construction"
  — measured 41 levelled commits, 22 off the agent, MAX RUN 3 against stall 5, "The seat could
  fire ZERO times"; `:86-90` Isaiah: "the seat counts COMMITS THAT DO NOT TOUCH THE AGENT, and the
  drift is TESTING, PLAYING GAMES AND CHASING METRICS".
  Commit `83664759`: "I recorded the 11:02 ruling against this drift and then spent two hours
  doing it. Recording a rule is not installing it -- and a measurement arrives wearing the clothes
  of discipline, which is what made the fence easy to walk through."
  COMMIT `f91c1f37`: "a guard whose failure path is never exercised cannot be told from one that
  cannot fail."

T5. COMMIT-BY-COMMIT FAILURES (verbatim subjects/bodies, all on four origin tips unless marked
  development-only):
  - `926c9658`: "a refutation that never retracts strangles the bin" — "Broken and mimicking
    success: promotions rise, refutations never retract, the cache forbids the aisles the growing
    parts bin just made affordable -- reach-failure falls (fewer bets) while reach falls with it."
    → the direct tether analogue of a permanent `line_dead` set.
  - `9da9c664`: "I BUILT A DUPLICATE SELECTOR ... SO THE AGENT WAS ACTING ON A LAXER CRITERION
    THAT I INVENTED, which is worse than not wiring it at all." Cause: "a stale line in the file
    I consult for what is built" said NOT INSTANTIATED when it was reached. → EXACT shape of the
    dead-line mistake: build from a stale map on top of a working mechanism.
  - `ffe446ab`: "Stale by success, against the guard written in CLAUDE.md in my own words."
  - `ae86eb0f`: "THE CHECK AGAINST BUILT-BUT-NEVER-WIRED WAS ITSELF NEVER WIRED, and RED."
    "AND MY FIRST FIX WAS WRONG IN A WAY WORTH KEEPING. It JUDGED ... and classified nothing".
  - `031bff26`: "the count assertion has been matching nothing, and the sheet cited it as working
    ... It passed every regeneration since by matching nothing".
  - `83c766c1`: "a null carrying a satisfying causal story is harder to doubt than a bare one, so
    the story is the thing to distrust."
  - `acdc83dc`: "A control chosen because it ought not to move, without checking whether it
    contains the thing being changed, is an arm and not a control." (the row counted three times,
    first two wrong)
  - `4a1cc5dd`: Isaiah 2026-11-03 r892: "Quitting is the last resort, and only where an external
    budget exists" — "a budget filter, never a verdict: Fig 9 :60".
  - `ced40256`: "routine does-not-pay is CORRECT ABSTENTION ... Every refused plan has reach 1"
    → abstention is a result, not a defect.
  - `0248d46c`: "the stale record nearly caused rebuilding an existing mechanism" (WATSON 47).
  - development-only `fcb17e97`: "baseline and effect were computed from the SAME frame pair, so
    no action could ever be credited (73/73 receipts: moved == baseline, 0 credits, Space forever)".
  - development-only `deb698c6` → `39e11090`: the dead line built and withdrawn (WATSONs 124/129).

T6. BRANCH COVERAGE (keyword census over docs at each tip):
  `failure mode` 80 on each of the three full origin tips, 84 local development, 0 on `core`;
  `collapse` 209/209/209/218; `refuse` ~894 on each origin tip, 915 local. `core` is the minimal
  kernel and carries ONLY the seven known failure modes in its CLAUDE.md. The doctrine is shared
  by all four full branches; the 2026-11-30 compiled catalogue exists only on local development.

===============================================================================
PART 4 — THE CROSS-REPO LAW
===============================================================================

Both repositories converged on the same shape, independently and earlier than WATSON 124:

  A refusal is legitimate only when it is:
    1. EARNED BY A REAL TRIAL — express-before-judge; a blocked/no-op trial records nothing
       (`falsified_ledger.py:11-14`, Ouroboros `O2`/`O3`).
    2. WEIGHTED, NOT BINARY — soft de-prioritisation in [0,1), never a hard ban
       (`falsified_ledger.py:16-17`; pariah toxicity cap `min(0.95, ...)`).
    3. DECAYING AND DEFEASIBLE — old rejections fade; decisive surprise reopens them
       (`falsified_ledger.py:19-23,145-159`; `e52ecf3` attempts==1 → <=3).
    4. CONTEXT-SCOPED AND REVERSIBLE — refuse the route in its context, keep the intention,
       take up the next one (WATSON 01 R-B/R-D); ranked reversible cuts (Fig 13 :1056).
    5. PAIRED WITH RE-ENGAGEMENT — make abstention non-absorbing; re-probe from a different
       cell; never let a refused parent stay refused when its repair arrives (`606f96a2`).
  And the SEAT's refusals must follow the same law: a threshold that only binds when convenient
  is not a threshold (`b7f1e856`); a check that matches nothing is not a check (`031bff26`);
  an overridden falsifier must be documented with the mechanism read (`48e71f85`); a stale map
  entry must be annotated, not trusted (`9da9c664`, M1, M7).

WATSON 124 violated all five. WATSON 129's six-family catalogue was right in direction but built
from one branch's working tree; this record is the all-branch source for it.

===============================================================================
PART 5 — STATE AND WHAT REMAINS
===============================================================================

  - Local `development` 44 commits ahead of `origin/development`, 0 behind. Nothing from the GARC
    episode has been pushed. Pushing is a separate decision — not taken here.
  - `CLAUDE.md` is tracked only on `core` (:103); on `development` it exists in the working tree
    and is untracked. That is why the annotated seven live in `02-THE_ALIGNMENT.md` on the full
    branches.
  - No git notes exist in either repo; there was nothing further to read.
  - No code was changed by this record. It is L2/record work; the code undo is already committed
    at `39e11090`.
  - USE: before building any mechanism, check it against Part 4's five clauses and against the
    family it resembles in Parts 2–3. The trigger is the same as M7: go to the write site and read
    the source on the branch that carries it, not the summary in the file you consult.
