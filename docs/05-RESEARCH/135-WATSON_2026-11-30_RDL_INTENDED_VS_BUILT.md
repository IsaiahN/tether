WATSON 135 — RDL as INTENDED vs as BUILT; correction to WATSON 134

USER, 2026-11-30: "thats not what RDL is meant to do, its meant to allow you to download data directly to the library and then put a filter on it that translates it in the format needed etc.... can you go to the repo commit history to see how it was supposed to work, maybe this is why it never matured"

WATSON 134 answered from the SHIPPED code (store/parser/release, search priority only). That is what
RDL IS, but it is not what RDL was FOR. This record corrects it from the commit history and the
original spec. WATSON 134 is kept as evidence of the narrower reading, not deleted.

===============================================================================
PART 1 — THE INTENDED PIPELINE (verbatim)
===============================================================================

`docs/05-RESEARCH/40-WATSON_2026-11-13_RECURSIVE_DIFFUSION_LEARNING.md`:
  :11 Isaiah: "we don't need to pretrain, we can just preload, but have a 'parser' transform the data
      lossily at the rates that a growing system would need, possibly also bridled to the average or
      mean library age. Then we have the information in a format the agent can understand, in the
      grammar it can understand, recallable, usable and composable in a way it can use."
  :17 "Preload, don't pretrain. Put the large corpus into the store as recorded material that has no
      standing yet."
  :18 "Parse lossily. A parser rewrites the corpus into the agent's grammar, losing detail on a
      schedule: detail-rich first, then more abstract, up a tier ladder."
  :20 "Let the ground train. Contact with the board decides what settles, what has to be composed,
      and what is out of closure. The recursion is the loop parser → agent → ground → parser."
  :146 Definition: "RDL gives a weightless agent the benefit of a large corpus without pretraining.
      The corpus is preloaded as recorded material with no standing. A parser rewrites it into the
      agent's grammar at rising levels of loss. Material is released to search at the rate the ground
      settles it. ... The ground does all the training."
  :60-64 "The ground trains; the parser only filters" — Fig 9 :60 "Use filters for the budget and
      witnesses for the verdict. Never let a filter hand you a verdict." "The parser is a filter: it
      orders and formats, and it never settles anything."
  :66-71 "Format matters more than volume ... the parser must emit terms together with their bonds
      and their refusal forms, in the agent's grammar."
  :150-156 the tier ladder: 1 detail-rich instances at the level of kinds; 2 regularities scored by
      contrast; 3 abstractions and strata; 4 core rules — "each tier is a lossier rewrite of the
      one below. Everything is recorded and nothing is reachable yet."
  :127-133 C1 form (head starts only, never recordings/solutions/move lists); C2 usability (bonds in
      the agent's grammar, a term with no route recorded not offered); C3 verdict ("Only contact with
      the ground settles a term"); C4 schedule; C5 independence (loss from contact statistics);
      C6 provenance.

`docs/03-DESIGN/RDL_BUILD_SPEC_2026-11-16.md` :3 — Isaiah 2026-11-16: "RDL matters most to me,
start working on it." :14 `Preload` carries `text` ("the head start in the agent's grammar"),
`bonds`, `refusal`, `attaches` by cluster. :17-18 header states "'standing': 'none (C3) ...'"; "No
field anywhere means standing."

THE SOURCE/DOWNLOAD HALF IS REAL AND NAMED: 40 :168-172 given.json 4,048 entries in 128 domains;
:206-210 WordNet 3.0 and ImageNet ids; :258 ConceptNet/FrameNet; :331-333 Isaiah's
"ImageNet(55) -> WordNet(78) -> Thesaurus -> Dictionary" chain. Commit `3fcbadbf` built the lexicon
groundwork (WordNet data.noun/index.noun, ILSVRC classes.py, thesaurus → 940,935 B
`library/lexicon_imagenet_wordnet.json`); `cc6607c4` the word map; `c2a1408e` WordNet/ConceptNet/
VerbNet vocabulary and relations.

===============================================================================
PART 2 — WHAT WAS BUILT, AND WHAT WAS REFUSED
===============================================================================

BUILT (all on `development` and `arc-solver-agent`):
  `f5b596ad` spec; `fa208f34` Piece 1 store + parser — "1494 preloads up the four-tier ladder,
  attached by cluster, with library/rdl_preload.json" (956,691 B on disk today); `cd557b07` Piece 2
  release/codified reach; `0b1245c2` Piece 3 agent wiring (TETHER_RDL default ON); `e01ad8f2`
  feedback clusters; `66e57a3c` deepcopy repair; `25258b05` two more ordering sites and parser
  rebuild; `79d5b7c3` handoff merge. Off-disk: `rdl_offer`/`rdl_settle`/`rdl_refuse` rows stamped
  pid/stage/tier/corpus/parser, counts as `rdl_n`.

NEVER BUILT / REFUSED:
  - 40 :3 "Status: FUTURE STATE. ... Nothing here is built or scheduled" (commit `72c554f`).
  - The TRANSLATOR INTO COMPOSABLE TERMS was explicitly REFUTED: WATSON 62 :78 "the corpus→Term
    bridge as first conceived is wrong; do not build it"; :91-95 "So 'compile preload bonds into
    Terms' ... is REFUTED by the write sites ... the missing thing is NOT a composer call — it is
    that priors are held as priority-only with no standing, by design (RDL spec's three quantities)";
    :103 "DECISION: do NOT build corpus_bridge.py." Commit `352bd614` (2026-11-22): "CORRECTION to
    WATSON 62 ... Do NOT build corpus_bridge ... No code changed." This is the step Isaiah described
    as "in a format the agent can understand, recallable, usable and composable" — refused.
  - The ImageNet class memory — the actual download-to-library endpoint — was DEFERRED by Isaiah
    2026-11-19 (WATSON 42 :68, :177): "do not start", even though all 294 train + 14 validation
    parquet files (142.8 GB) were present.
  - The feedback half never fired in the available habitat: `CHECK_INSTRUMENT_AUDIT_2026-11-19.md:29`
    "only `rdl_release`×1 and `rdl_offer`×4 appear; `rdl_settle`/`rdl_refuse` never fire because
    `term_entry` stays empty ... a test-world limitation, not a defect. Fabricating a gridworld path
    would be a synthetic solve." `STATE_OF_THE_AGENT.md:7`: "RDL is partly working ... but the
    ground-feedback half never fires on gridworld."
  - Proving runs T1–T4 (WATSON 40 :390-393) and the between-generation parser loop were owed; voice,
    visual lexicon, layer-D depth boards all "planned, not built".

===============================================================================
PART 3 — WHY IT NEVER MATURED (the structural cause)
===============================================================================

Put the two halves together and the contraction is visible:

  1. The composer composes only over SETTLED terms. `demo.py` prints it: "`units()` promotes settled
     terms into the composition alphabet, so an unsettled term reaching it would let the agent build
     on something the ground never confirmed." LIB §12.0 is the same entry rule.
  2. C3 forbids a preload from ever having standing ("preloaded material has no standing until the
     board pays"), and the shipped parser/release enforce it at the write sites (`rdl_store.py:9-10`,
     `rdl_release.py:7`, `tether.py:2021-2024`).
  3. Therefore the thing Isaiah asked for — preloaded material "recallable, usable and composable in
     a way it can use" — is impossible as built: a preload can ORDER a lookup but can never be
     composed over, because nothing can settle it into the alphabet without C3 being broken.
  4. WATSON 62 saw the gap and refused to bridge it, on the grounds that the bridge as conceived
     would hand standing to a prior. That refusal is correct under the three-quantity spec — and it
     leaves the promise unfulfilled. The loop "parser → agent → ground → parser" was never closed:
     the parser half runs, the ground half never fires in the available habitat, and the translation
     half is forbidden.

So the answer to "maybe this is why it never matured" is YES — but the cause is not a missing file.
It is a design contradiction between the PROMISE (load data → translate → composable/usable) and the
ENTRY RULE (nothing is composable until the ground pays, and a preload never has standing). The
architecture solved it by narrowing RDL to search priority, which is honest and keeps the ablation
clean, and that is precisely why the larger promise was never delivered.

FIGURE CENSUS: Fig 1 residual per slot A · Fig 2 checker cannot produce what it checks A · Fig 3
dependency order A · Fig 4 :773 methods up / head starts down A (bearing) · Fig 5 mint-if-pays A ·
Fig 6 inheritance/re-derivation A · Fig 9 filters never hand verdicts A (bearing) · Fig 11 contact /
substituted habitat A · Fig 12 two currencies A · Fig 13 standing from ground A. Strained: none.

WHAT WOULD REOPEN IT (derivatives, not rulings):
  - Re-derive WATSON 62 against a narrower object: not "compile preload bonds into Terms with
    standing" (refuted), but a CANDIDATE-OFFER path where a preload is tried by the loop and settled
    by the ground in-episode, then promoted by the existing bargain. It gets standing the same way
    every other term does; the parser still never judges.
  - Close the ground half honestly: a per-game seat-side reading that can actually fire `rdl_settle`
    / `rdl_refuse` on a real board instead of gridworld's empty `term_entry` — labelled LOCAL, never
    reported as online.
  - Resolve the deferred ImageNet memory with Isaiah; the 142.8 GB is present but the decision to
    load it was withheld and is his.
  - Measure before building: F346's reach run (spy CALLS with a denominator) on the preload path.
  Nothing here changes code. This is a correction to the record and a derivation of the gap.
