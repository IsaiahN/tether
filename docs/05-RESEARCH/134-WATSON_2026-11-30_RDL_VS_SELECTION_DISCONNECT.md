WATSON 134 — the RDL / trial-and-error "quandary": there is no contradiction, there is a missing half

USER, 2026-11-30: "the agent should be able to get smarter by contact and learning through trial and error. but it also doesnt require pretraining because you can just load data into it via RDL. so explain the disconnect for why it cant beat these games"

RESIDUAL (effect terms): two claims both feel sufficient — learning by contact, and loading knowledge
through RDL — yet the agent sits at the do-nothing floor. Describe the effect before looking: the
agent can SAY more than it can DO; loaded data and earned terms do not change the next action.

CENSUS first: what each claim actually is, in the code, before any explanation.

RDL (verified at the write sites, not from a map):
  - `rdl_store.py` docstring: "A Preload is a HEAD START, never a verdict ... No field here means
    standing, and nothing in this module settles anything (C3): 'preloaded material has no standing
    until the board pays'."
  - `rdl_release.py`: "THIS MODULE SETS SEARCH PRIORITY ONLY: NEVER REACH, NEVER STANDING. ... It
    adds nothing to the library, makes nothing reachable ... and writes no standing. Tier, release
    and the reach policy order a lookup; the ground alone settles."
  - `tether.py:2021-2024`: "by rdl_release.priority. It never makes anything reachable, never adds
    to the library, never writes standing ... Feedback (C5): rdl_offer / rdl_settle / rdl_refuse
    increments (rdl_n ...)."
  => RDL is the DOWN direction of Fig 4 :773 "Only methods cross up. Only head starts come down."
     It is a SEARCH ORDER over a vocabulary, explicitly forbidden from conferring standing.

TRIAL AND ERROR is the UP direction: Fig 5 "mint if the description length pays"; a term settles
when the ground pays (Fig 13); Fig 1 per-slot residual; Fig 11 "capability is a property of
agent-and-habitat ... an improvement that does not change contact changes nothing."

DERIVATION (figures decide):
  - Fig 4 :773 the two directions are complementary, not substitutes. RDL supplies head starts;
    only the ground can confer standing. Loading data cannot do the selecting.
  - Fig 2 "Soundness requires the checker to be unable to produce what it is checking" — if RDL
    could settle a term, the agent would be retrieving what was loaded, and the ablation (terminal
    condition clause 3: wipe Γ; the win must survive) could not tell a composer from a lookup table.
    The thing that would make RDL "beat the games" is exactly the thing the claim forbids.
  - Fig 11 "a synthetic solve proves wiring and never capability" and "an improvement that does
    not change contact changes nothing" — vocabulary size and preload coverage are frame-internal.
  - Fig 10 "the seat that keeps the ground reachable, and what it may never author" — a ground
    reading the seat fabricates would be authored, not observed.
  Verdict: TRIANGULATED (Fig 4 + Fig 2 + Fig 11 + Fig 10), low overlap.

THE EXPERIMENT THAT SETTLES THE QUANDARY (already run, re-read): F220/F223 —
  ATOMS ONLY (lib 48, ZERO minted terms) 9/150, 1 of 120, 3, 19
  trained lib 329 / lib 401 / sweep final lib 91 — IDENTICAL on every field.
  "the probe's fields move freely ACROSS BOARDS and not at all ACROSS LIBRARIES."
A 48-term cold library and a 401-term trained library produce byte-identical behaviour. Loading data
does not reach behaviour. That is the disconnect, measured, not inferred.

WHY TRIAL AND ERROR DOES NOT CLOSE THE GAP EITHER (each link, with its measured denominator):
  1. GROUND: `arc_online.py` — "every `levels_completed` this project has read came off a frame
     the LOCAL wrapper produced"; the online runner "REFUSES RATHER THAN FALLS BACK". GARC's
     `Observation` has no score field and the score readers are withheld (WATSONs 103/118). The
     agent has pixels and a terminal scalar, not a per-step ground to settle against.
  2. RESIDUAL → BET: GARC F1 — the ranking was computed and discarded; F2 — the held-key read
     pointed at a field the harness never sends; F3 — the book was wiped each early step (W131).
     A residual that does not reach the pick cannot be learned from.
  3. MINT → STICK: "94% of mints re-derive a recipe already held"; `"translate . recolour" minted
     137 TIMES`; "A recipe the ground has confirmed and a recipe never once tried rank identically."
     "settle events 89 · demote events 84 · net 5" — "Confirmation happens 89 times; what fails is
     that it does not STICK." (F203/F229)
  4. MULTI-STEP: "routines adopted 0 and chunk_reuse 0 in ALL FOURTEEN board-depth readings"; W87 —
     "the carried treatment never existed" (every refused plan had reach 1, so the refusals were
     CORRECT). No settled routine ever existed to transfer.
  5. REACH: F346 — ARC 24 of 54 modules reached; 44 of 66 wrapped functions CALLED, 22 NEVER;
     "ALL SEVEN OF routine.py's PUBLIC FUNCTIONS ARE AT ZERO". `composer.py` is "an ORPHAN, AND IT
     IS FIREWALLED BY DESIGN" (LIB §12.11). Loaded or built structures need not be on the path.

CONSEQUENCE FOR "KEEP TRAINING ON THE PUBLIC SET": another pass over the public games with the
current loop would add receipts and terms, and F220/F223 predict no behavioural change — the exact
failure the record names "producers without consumers" (Ouroboros `5f96e214`) and "INSTRUMENTS
THAT LIE" (`40baceb2`). The public set is easy on purpose and its local score is not the server's;
it cannot supply the missing standing by itself.

WHAT WOULD CLOSE THE DISCONNECT (each a means, none an answer):
  a. A ground reading per decision that the agent can settle against, seat-side and honest — the
     local wrapper must be labelled as local, never reported as online (arc_online already refuses).
     In GARC, per-game receipts from the SAME instance the scorer uses, with no game id in any
     decision (W100).
  b. Make settledness reach retrieval: a ground-confirmed recipe must outrank an untried one. This
     does NOT edit the price `pays(cost,left,base)` (that would be a species change, W54/M2) — it
     changes only lookup order, which RDL already does by priority.
  c. Make a settlement STICK: a usage/activity signal on a part (LVC:69 "tether has no usage/activity
     signal on a part yet") plus the unbuilt "what-not-to-do half — refutation cache, demotion,
     conflict-driven clause learning ... It is the blade that was always going to do the work".
     Every refusal must stay earned, weighted, decaying, defeasible, context-scoped and re-engageable
     (WATSON 130's cross-repo law).
  d. Verify reach before building: F346's run (spy CALLS with a denominator), not a grep or a map.
  e. Run the pre-registered feeder spacing sweep at a scale that can show the cliff (1.3% of the
     specified curriculum has been attempted so far; W69/F228). Cost is the real constraint: 26 s
     an action, one agent, no population.

PLAIN ANSWER: RDL is a head start, not learning. It can hand the agent things to SAY and an order in
which to look; it is forbidden by its own spec from giving them standing or reach. Trial-and-error
is the only way anything earns standing, and in the current build that chain is broken at the ground,
at the residual→bet link, at stick, and at reach. So the agent can recite a larger vocabulary and
still act as if it had none — which is exactly what F220/F223 measured. It cannot beat the games
not because it lacks data or a loop, but because nothing in the loop converts contact into a settled
method that reaches the next action.

No capability claim. This is a derivation and a record, not a run.
