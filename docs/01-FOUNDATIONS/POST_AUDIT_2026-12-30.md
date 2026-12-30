# Post Audit, 2026-12-30: nine posts, Substack and Medium

Scope: all nine posts on both platforms (18 URLs supplied by the author),
audited against `isaiah_style_editing_manual.md` (Register 1 default,
four-tier emphasis with Tier 1 capped at 2 to 4 per piece and Tier 2 at
roughly a dozen per long piece, H3 plain-language headers, hedged
absolutes, gloss-in-parens, Tier 1 build-order close), plus the reader
feedback from MaxisGreat and the Gemini review quoted in the commission.

Method: fetched all 18 pages, extracted article text and tag counts
locally, and diffed each Substack/Medium pair word by word. Full texts
and metrics are staged under the session temp folder `post-audit/`.
No em dashes in this document.

**Validation set (author-set, 2026-12-30): the writing rules in
`isaiah_style_editing_manual.md` are the validation criteria for the
blog posts.** The MaxisGreat and Gemini feedback is input to consider
with a grain, never a pass/fail standard. Every finding below is
checked against the manual, including its amendments: the three
registers and the amended Register 3 close (S1), the four-tier emphasis
system as re-read by S22 Lesson 6 (the author's bold is sentence-level
structural signposting, people over mechanism, not phrase decoration;
double blockquotes allowed), plain reader-benefit headers split to H4
beats past about four paragraphs (S4, S22 Lesson 7), hedged absolutes
arriving in the author's pass rather than pre-hedged in draft (S5.1,
S10.4), gloss-in-parens (S5.12), additive one-word precision before
rewriting (S5.13), human-register verbs and agents (S5.14 to S5.16),
the vocabulary bridge to fields that already run the mechanism (S18),
the generating-pretext test for any repeated form (S19), and the
per-point case lens (S20). Titles and subtitles must also pass the
is/means test (S21 Lesson 1) and the subtitle stakes and scarcity
tests (S20, S22 Lesson 9). Provenance is open and public-mirror only,
inside-context cut to zero (S21 Lesson 2, S22 Lessons 2 and 3). One
everyday exemplar worked to depth carries any universal claim (S22
Lesson 1); at most one visceral beat per piece (S22 Lesson 4);
parentheticals widen specificity rather than replacing terms (S22
Lesson 5); and where the title already issues the command, the body
ends on the largest frame instead of repeating the instruction (S22
Lesson 8). Bold-tag counts in the table are therefore a screening
metric only: the validation question is whether each bold span is a
structural step of the case, which is the author's edit-pass call.

## Headline finding: the pairs are the same text

Every Substack/Medium pair is word-identical for practical purposes
(sequence ratio 0.968 to 0.997; the only differences are platform chrome
such as listen buttons and Medium's image captions). So one declaude
pass per post serves both platforms, and "update both so they are up to
date" is a publish-twice job, not a rewrite-twice job. The Arrival pair
also now carries the new infographic figures on both platforms (swapped
2026-12-30, verified live on Substack; Medium confirmed published).

## Per-post metrics (Substack counts; Medium within a few tags)

| Post | Words | Bold tags | Italic tags | Em dashes | Verdict |
|---|---:|---:|---:|---:|---|
| How Intelligence Actually Works | 12,198 | 603 | 152 | 0 | Worst offender. Bold quota exceeded by roughly 50x. |
| Arrival of the Fittest | 4,471 | 113 | 118 | 7 | Over-bolded 10x; em dashes present; figure-led, text is figure captions. |
| Decoding Tacit Knowledge | 4,322 | 64 | 9 | 0 | Over-bolded; otherwise closest to manual. |
| How a Society of Agents Would Work | 4,500 | 70 | 15 | 0 | Over-bolded 6x. |
| Recursive Self-Improvement Trap | 4,879 | 43 | 5 | 0 | Over-bolded 4x; metaphysics close, no Tier 1 build order. |
| They're Scanning Books | 2,755 | 38 | 37 | 0 (6 on Medium) | Medium copy has em dashes Substack does not. |
| Library of Babel | 1,591 | 43 | 11 | 0 | Bold density highest after How Intelligence. |
| Last Mile of Intelligence | 2,997 | 54 | 11 | 0 | The manual's own exemplar; still over Tier 2 quota in absolute count. |
| Hard Problem Is About Source | 594 | 32 | 13 | 0 | Short piece, bold on nearly every other sentence. |

## Violations by manual section

1. **Emphasis (manual S2).** Every post breaches the Tier 2 quota.
   How Intelligence Actually Works is the extreme: 603 bold tags in
   12,198 words, roughly one bold span per 20 words. Per S22 Lesson 6
   the fix is not a mechanical quota: sentence-level bold that marks a
   structural step of the case is the author's own signposting and
   stays. Phrase-level bold that merely emphasizes inside a sentence
   is demoted to plain, and candidate Tier 1 blockquotes are proposed
   for the author's promotion, not decided in draft (S10.3).
2. **Headers (manual S4).** How Intelligence Actually Works uses four
   "Thought Experiment:" headers. The manual bans lecture staging of
   that form (Register 1: no "Thought Experiment:" headers). Rename to
   the activity the section performs, e.g. "How was this color made?"
   Other posts are mostly compliant; "The Merciless Ground" (RSI Trap)
   is a metaphor header and should become a plain concept.
3. **Aphorism cadence (manual S5.4, S6).** Confirmed instances, quoted
   from the live text: "The mapping is not a means to intelligence; the
   mapping is the intelligence" (appears twice in How Intelligence,
   opening and close, which also violates the duplicate rule);
   "indiscernibility is not identity"; "one case can close, while the
   other can only stay open"; "Intelligence is not what we think it
   is" (subtitle). Keep at most one of each pair, plain register.
4. **Hedged absolutes (manual S5.1).** "applies to all known systems
   and entities on every level" (RSI Trap opening, Tether paper
   abstract, tether-lean blockquote) is an unlicensed absolute. It
   survived in tether-lean per the author's "do not soften it"
   instruction, and is hedged in the paper revision instead.
5. **Metaphysical close (manual S1, Register 3).** RSI Trap closes on
   provenance metaphysics and a contribution statement, with no Tier 1
   build order and no human outcome named. Needs the amended close:
   human outcome, reader questions in plain words, title dovetail.
6. **Em dashes.** Arrival (7, both platforms) and Scanning Books on
   Medium (6) breach the house zero-em-dash rule. Mechanical fix.
7. **Dedup close (manual S5.4).** How Intelligence repeats its opening
   paragraph verbatim at the close. Cut the repeat; end on the build
   order material instead.

## Vocabulary bridge (the MaxisGreat point, verified by counts)

Standard-term counts in the live posts are near zero, which quantifies
the "invented jargon" complaint. The bridge the revision applies,
house term first use glossed with the established term (manual S5.12):

| House term | Established term | Live occurrences of established term |
|---|---|---|
| anchor / ground (refusing) | exogenous ground truth; an oracle not subject to Goodharting | 0 |
| correlated agreement | conditional independence; effective sample size (Neff) | 1 ("effective sample size", Society) |
| self-referential drift | model collapse; echo chambers | 1 ("model collapse", Scanning Books) |
| projection / provenance loss | non-injective map; inverse problem | 0 |
| distinction horizon | observational equivalence / bisimulation | 0 |
| RLVR | reinforcement learning with verifiable rewards | 2 (named, unglossed) |

Figure 2's three panels now show three different topologies (mutual
update triangle, shared source, fixed anchor) and the market is
explicitly excluded as an anchor, per the feedback (already applied in
the V4 figure set; the post text of Arrival should say the same, which
its Fig 2 caption now does).

## Inflated framing (Gemini review, taken with a grain)

- "How Intelligence Actually Works" plus subtitle "Intelligence is not
  what we think it is" promises a paradigm shift; the content is a tour
  of non-injective maps, operational equivalence and external
  verification. Recommendation: keep the title (it is the corpus link
  anchor everywhere), change the subtitle to state the landscape, e.g.
  "Why some differences can never be recovered from a projection, and
  what that costs intelligence systems." Manual S20 subtitle rule.
- The specification-gap point (kernel checks internal consistency, not
  faithfulness of definitions) is already stated in the Tether paper's
  grades and in tether's README. The prestige paper revision states it
  in the abstract in one plain sentence.

## What was changed in this pass

- Tether paper (`papers/tether/main.tex`, new version 10 in PvNP-Lean):
  abstract rewritten in declaude register (hedged scope, one plain
  sentence on what the kernel does and does not certify, standard-term
  bridges named); authority line corrected (Lean definitions are the
  source of truth, figures are faithful translations; the inverted
  hierarchy is removed from the paper only); PvNP-Lean repository name
  and URL removed from the title footnote (DOI links kept, same as the
  v6 removal the footnote already records).
- tether-lean README: PvNP-Lean mentions removed (record link, related
  repositories bullet, one-way connection paragraph rewritten without
  the name). Claims untouched, per instruction. Figures already byte
  identical to the tether V4 set (md5 verified, 14 of 14 SVGs).
- tether repo: zero PvNP mentions in markdown already (grep verified);
  no change needed there.
- Programme paper: it is the corridor programme paper, PvNP mentions
  stay (2 occurrences, in scope statements). Not a tether paper.

## Rule-by-rule validation (all nine posts, against the manual)

Screened 2026-12-30 against the validation set above. Verdicts:
**Flag** = mechanical evidence against a rule; **Author-call** = the
rule is an edit-pass judgment (S22 Lesson 6 bold, S20 case lens, S19
generating pretext) and cannot be settled by counts.

| Post | Registers S1 (2nd person, close) | Emphasis S2/S22L6 | Headers S4/S22L7 | Hedges S5.1 | Provenance S22L2/L3 | Other |
|---|---|---|---|---|---|---|
| RSI Trap | Flag: 59 you, but close has no build-order imperative | Author-call: 43 bold, 2 blockquotes | Flag: metaphor headers (Blank Slate, Merciless Ground, Double Take) | Flag: 28 absolutes, 2 hedges | Flag: 7 repo links, public mirrors owed | PvNP 0, visceral 0, em dash 0 |
| Tacit Knowledge | Flag: close imperative absent | Author-call: 64 bold, 2 blockquotes | Pass: 14 H3, plain headers | Flag: 17 vs 1 | Pass: 0 repo links | Cleanest of the long posts |
| Society of Agents | Flag: only 7 second-person in 4,500 words (professorial risk) | Author-call: 70 bold, 1 blockquote (thin blockquote coverage, S3) | Pass: 12 H3 | Flag: 33 vs 3 | Flag: 4 repo links | — |
| Library of Babel | Pass-ish: 65 you, close imperative present | Author-call: 43 bold in 1,591 words (densest after How Intelligence) | Flag: only 2 of 12 headers are H3 | Flag: 7 vs 1 | Pass | — |
| How Intelligence | Flag: close repeats opening verbatim (S5.4) | Flag screen: 603 bold, 29 blockquotes; sentence-level structural check owed per post in edit pass | Flag: 5 "Thought Experiment:" headers (S1/S4 ban) | Flag: 34 vs 2 | Pass-ish: 1 repo link | Is/means test fails on subtitle (S21) |
| Scanning Books | Flag: 4 second-person in 2,755 words; no close imperative | Author-call: 38 bold, 8 blockquotes | Flag: 13 H2 headers, manual wants H3 | Flag: 12 vs 2 | Pass | Medium copy: 6 em dashes |
| Hard Problem | Flag: short piece, no close imperative | Author-call: 32 bold in 594 words | Flag: H2 headers | Pass-ish: 2 absolutes, 0 hedges (nothing to hedge yet) | Pass | — |
| Arrival | Flag: figure-caption text, 7 second-person; no prose close | Author-call: pass done for figures, text bold 113 | Pass: 21 H3 | Flag: 18 vs 0 | Pass-ish: 1 repo link | Flag: 7 em dashes, both platforms |
| Last Mile | Pass: the manual's own exemplar (Friday Game, build-order close) | Author-call: 54 bold, 7 blockquotes; his published pass already applied | Pass: 12 H3; "Binder/Tape" headers are body-earned (S19.4) | Flag screen: 44 absolutes vs 4 hedges, but hedges are his pass (S10.4), already applied in the published diff | Pass: 0 repo links | Gloss-in-parens present (1 clear case) |

Passes common to all nine: zero PvNP mentions, zero visceral beats
(S22 Lesson 4), zero author-feeling asides of the banned forms
(S5.2/S6), zero ledger/run-stamp inside-context (S22 Lesson 2) except
the repo-link flags above. Gloss-in-parens screened near-zero outside
Last Mile by regex; that check is inconclusive mechanically and needs
a read-through in the edit pass, as do the S19 generating-pretext and
S20 case-lens judgments per section.

## Applied after the audit (author-approved 2026-12-30)

- Em dashes removed from the live posts: Arrival on Substack and
  Medium (7 each: three body dashes become colon/comma/semicolon, the
  divider becomes `* * *`) and Scanning Books on Medium (6, divider).
  Verified zero on all three live pages. Links left as they were, per
  the author.
- Operators and Symbols tables rebuilt in the V4 system (cream,
  espresso, teal/coral/amber, Arial, tall canvas, plain-first caption
  strip; all original row text, symmetry/bond-cost sections and both
  amendments preserved). `FIGURES_TEXT` regenerated, check passes.
  Synced to tether-lean. New table PNGs also swapped into the Arrival
  post on Substack and Medium (published).
- Tables uploaded to the repos at the author's approval: tether
  `general-agent` at `cb0abebf`, tether-lean `main` at `702c14d`
  (includes the archive file, two-layer README wording, and the
  post-audit presence in tether).
- Arrival text pass on both platforms: the 13 phrase-level body bolds
  demoted to plain per S22 Lesson 6 (simulated, unreachable, too big,
  proof of provenance, against RLVR, and similar); sentence-level,
  heading and citation bold kept. 113 to 100 bold spans on Substack,
  99 on Medium. Law hedges and any fuller rewrite remain the author's
  edit pass per S10, not done here.

## Remaining, in order

1. Author edit pass on the declaude drafts (manual S10/S12: the draft
   is the seed; his pass settles register and hedges). Staged drafts
   cover How Intelligence Actually Works and Arrival first (worst
   offenders, most linked-from).
2. Publish each revised text to Substack, then Medium (same text).
   Arrival figures are already live on both; text pass still owed.
3. Mint Tether paper v10 on Zenodo once the author calls the figure
   set finished (figures are committed in tether at `3f859ff2` and
   synced to tether-lean at `b2209c7`; the working tree rule in the
   ledger still applies until he calls it).
4. New SVGs beyond the Arrival set: none of the other eight posts
   carry figures; the Operators and Symbols tables are now restyled
   into V4 (see Applied section above).
