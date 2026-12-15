WATSON 162 — capability audit of the agent path (two full parallel reads, consolidated)

USER: "Can you read the entire codebase yet to audit the agents capability".
METHOD: two read-only readers in parallel -- (1) the core loop: tether.py (targeted sections
around the loop, choose, perceive, route, mint, settle, promote, retarget, the reuse sweep),
gamma.py, interface.py, ledger.py, lineage.py, store.py, grammar.py, compile_term.py, reach.py,
routine.py, condition.py, instruments.py; (2) perception and habitat: arc_*.py, sensors.py,
relations.py, affordance.py, can_ledger.py, probe.py, nsm_parse.py, brief_read.py, ocr_read.py,
garc_world.py, rdl_*.py. No file was edited.

THE SEVEN LINKS, AS FOUND (entry points and state):
  PERCEIVE   tether.py:17985 `perceive` -> per-slot residual at :18268-18270; consumed by route
             (:32214) and settle (:32380). Sound.
  BET        tether.py:21841 `choose`; the action is chosen, the typed utterance is written after.
  BE WRONG   the miss is priced in bits and charged (:19886-19891); outstanding only falls by
             `explain`. Consumed by route, settle, understanding.
  MINT       tether.py:28710 -> `_mint` :28991; closure over units, `_cannot_pay`, then `pays`.
  SETTLE     tether.py:30736; the term that MADE the prediction is judged (:30748); ceiling per
             slot; a hit on a candidate tips only if it beat the null.
  PROMOTE    tether.py:17924; `gamma.promote` writes primitives + stamp.
  IMPORT     tether.py:6634 retarget; lineage boundary -> load_blob.

RANKED CONCERNS (each with its file:line evidence in the audit above):
  1. THE BET IS A RECORD, NOT AN INPUT. The WANT/GROUND/DERIVE/PAY utterance is consumed by no
     decision. tether.py:31020-31023: "the utterance is a VETO -- and it has never fired. This
     changes what the agent SAYS it wants and what type-checks, not what it does."
  2. THE SEARCH IS BOUNDED BY FOUR FIXED NUMBERS: Config.max_depth 3 (:5033), budget 4000
     (:5039), work_budget 15000 (:5050), STEP_BUDGET 50000 (:1999); ARC overrides to
     max_depth=4, work 5000, budget 4000 (arc_holdout.py:247-248, 471, 474). The record itself
     says depth mixes a compute bound with the toy world's calibration (arc_holdout.py:224-227).
  3. ONLY TWO BASE STREAMS ARE ASKED: ("val","val") and (slot_type, OBJ) (:29153-29156); the file
     says so: "More instances, never more structures" (:29163-29164).
  4. PROMOTION DOES NOT FEED THE LOOP: `is_primitive`/`primitives` are read only by `_promote`
     itself, feeder.py:344 and the ablation via admissions; units() admits by settledness.
  5. THE BOND CHOICE IS FREE IN THE PRICE: BONDS = 1 (:526) makes log2(bonds) = 0 in term_bits
     (:4722-4723) and _bits (:14043), while the operand tree is priced among 7 bonds (:7829).
  6. THE REJECTION CEILING IS FIXED (REJECTION_CEILING = 2.0, gamma.py:175) while its halflife
     becomes the agent's; gamma.py:169-174 says a term refused every eight ticks forever is
     never unsettled.
  7. MIN_REPEAT = 2 (self_family.py:45) is the single bar behind the selector, arrival,
     persistence, the quorum and road-closed.
  8. A GAP-SHAPE REFUSAL IS PERMANENT until the vocabulary grows and it REMOVES units from the
     search (:24899-24900, :24984-25006): "Lifted only by growth ... never by a clock".
  9. OF 28 ARM-OFF DEFAULTS, most are checks or inverted NO_* switches; the behavioural ones are
     TETHER_PICK_TIER, TETHER_REACH_PAID, TETHER_MEMO_ADMIT, TETHER_DIVIDE_CREDIT, TETHER_NOT_ATOM,
     TETHER_W_EVICT_EVERY_STEP, TETHER_HOLD. No seven-link core mechanism is OFF.
 10. THE LINK DIAGNOSTIC COVERS FOUR OF SEVEN AND DEFAULTS TO "3 - the objective"
     (:32547-32558): a run failing at the bet reads as failing at the objective.
 11. RECORD-ONLY BY THEIR OWN DOCSTRINGS: _completion_sweep, _muse, the rehearsal grade,
     _settle_pred.
 12. DEAD CODE WITH A FALSE CALLER CLAIM: quit_met_close (:9287) says "called by the runner at a
     game's end" and no runner calls it; _inv_left (:14049) and _space_survivors (:20441)
     unreferenced.
 13. DETERMINISTIC TIE-BREAKS decide when evidence is symmetric (:22432, :22447, :22116).
 14. THE RESIDUAL'S CODE IS UNIFORM WHILE THE TERM'S PRICE IS NOT (correction_bits :4674-4677 vs
     _bits :14040-14043), reported by explain's clamp and not resolved.
 15. CONTACT AND PER-BOARD MEMORIES accumulate and never clear within a level.
 16. THE GAME-LOSS VETO's release "rests on an absence" (interface.py:677-694).

FROM THE PERCEPTION AUDIT (its addendum, confirming module reach):
  - `nsm_parse` is imported only by `brief_read`, and `brief_read`/`ocr_read` only by tests -- the
    whole brief-reading front end is OFF the agent path.
  - `can_ledger` is used by tether.py (:28140-28218) and tests; `arc_lens` only by arc_check;
    `arc_self` by arc_screen and arc_world; `rdl_release`/`rdl_translate` by tether.py and tests;
    `rdl_parse` also by lineage.py (the RDL rebuild at lineage save, :2053-2057).
  - The RDL modules still load, release and translate without ever conferring standing, and the
    GARC notebook still runs `PixelAgent` rather than `GARCWorld` + `tether.Agent`.

WHAT IS SOLID (the audit's own closing): the residual->route->mint->settle->units cycle is
genuinely closed and per-slot; the bargain is one rule at every site (`pays`, :4875); refutations
are weighted rather than banned; the import path names every loss; and no game identity reaches
the agent (AGENT_GAME = "stream", arc_holdout.py:477).

ONE-LINE VERDICT: the engine is complete and honestly recorded; what limits general capability is
that several of its own decisions are pre-answered by constants or fixed orders, and several of
its producers never reach a consumer -- the BET utterance being the largest.
