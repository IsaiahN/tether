WATSON 151 — the sentence model: NSM segments, the nets fill each element

USER, 2026-11-30: "deconstruct whatever OCR shows you by parsing it through NSM grammar as a
filter" and "so you can categorize this is a verb, this is a subject, this is a filler etc via
synonym" and "then you push the individual meanings through wordnet, verbnet, conceptnet etc.
thats how you build the model of the sentence".

DERIVATION (figures): Fig 9 :60 "Use filters for the budget and witnesses for the verdict. Never
let a filter hand you a verdict" -> the NSM role FILTERS senses; the board still decides. Fig 6
"describe it before you go looking" -> the role is read from the sentence before a sense is
chosen. Fig 12 :467 "Nothing composes over what was never admitted as a part" -> a token with no
declared role is recorded UNKNOWN, never given an invented meaning. Fig 10 -> the state machine's
rules are a declared convention, written in the module.

BUILT:
  `nsm_parse.py`
    - `nsm_vocabulary()`: the NSM lexemes from `library/grammar.json` frames_nsm.primes_full
      (declared data, not a hand list).
    - `parse(text, nsm, pos_of)`: a declared state machine -> one ROLE per token: after a
      DETERMINER a THING; after "to"/a MODAL an ACTION; line-initial content an ACTION; after an
      ACTION its object; an NSM word its own category; else UNKNOWN.
      Its POS correction uses `library/vocabulary.json` (WordNet POS only; the 'vn' VerbNet key
      is filtered out): a verb-capable word after an ACTION is a new imperative when another
      content word follows (or when it is verb-only), so "EXIT PRESS SPACE" is two imperatives,
      not a verb and its object.
    - `allowed_relations(role)`: THING keeps IsA/HasProperty (what it IS); ACTION keeps
      CapableOf/UsedFor/ReceivesAction (what it CAN DO); an unknown role returns None, so the
      filter abstains rather than cuts.
  `brief_read.sentence_model(text, synonym_index, edges, vocabulary, nsm)`: per token it records
    role, category (predicate / argument / function / unknown), WordNet POS, library entries and
    role-filtered ConceptNet targets; it groups them into the sentence's predicates, arguments
    and function words. Ties are kept; nothing is chosen.

MEASURED (`tests/test_ocr_read.py`, the real OCR on a rendered screen):
  OCR: 'EXIT PRESS SPACE TO START AVOID THE ENEMY'
  predicates: avoid, press, start, exit · arguments: enemy, space · function: the, to
  POS resolved for exit, enemy, space from the vocabulary; the role filter never widened the
  relation set. A blank screen abstains; unknown words are recorded unknown.

HONEST LIMITS: this is a surface parser over a declared vocabulary, not a full NSM paraphrase
(the frames' argument structure -- DO/BE/HAPPEN with roles -- is not yet built from these rows).
ConceptNet targets remain word-level and noisy ("press -> mean_to_iron") because ties are kept on
purpose. It reads and proposes; it is NOT a capability claim, and no board has changed from it.

FIGURE CENSUS: Fig 1 per-slot A · Fig 6 describe-then-look A · Fig 9 filters not verdicts A ·
Fig 10 declared convention A · Fig 12 admitted parts A. Strained: none.
