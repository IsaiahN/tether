WATSON 150 — words on the screen -> concepts -> intentions (OCR + the declared readers)

USER, 2026-11-30: "is there a way to give it OCR ... if it could interpret words -> wordnet,
verbnet, etc net ---> library of understanding it would know what to do" and later "i need real
OCR and i need it cheap, python library shaped and low space" and "concept net as well. like if it
sees an exit sign it could read exit and infer what the intention is".

SOURCES SEARCHED (world, read this session): sumoocr (1.8 MB, 1M params, ONNX CPU, Apache-2.0),
tinyocr-onnx (3.1 MB but Python 3.12 only -- cannot install on 3.13), g-ocr (~30 MB, German
recognizer), occular-ocr (ONNX, Windows wheel, 3.8-3.14), indra-ocr (114 MB document pipeline),
OnnxTR (quantized docTR). Chosen on the three stated criteria: **sumoocr**, the smallest, CPU,
no PyTorch, pip installable.

DERIVATION (figures): Fig 1 residual per slot -- text on screen is contact, read it. Fig 9 :60
filters for the budget, witnesses for the verdict -- the OCR proposes words, the concept sources
propose meanings, the board decides. Fig 10 -- MIN_CONF is a declared convention, and a low
confidence line is RECORDED as abstained, never dropped silently. Fig 6 -- ties are kept.

BUILT (two modules, no arm needed; both lazy and OFF by not being called):
  `ocr_read.py`  lines(image) -> (read, abstained) with text/conf/box, MIN_CONF = 0.5 declared;
                 text_of(image). Lazy `from sumoocr import SumoOCR`.
  `brief_read.py` read(text, synonym_index, edges) -> one row per content word: library entries
                 (`word_map.json` synonym_index), ConceptNet targets (`relations.json` edges,
                 IsA / HasProperty / CapableOf / UsedFor / ReceivesAction), source named, an
                 unknown word recorded as unknown; intentions(rows) -> {can, is, unknown}, ties kept.

MEASURED (`tests/test_ocr_read.py`, real engine, rendered game-style screen):
  OCR read: "EXIT PRESS SPACE TO START AVOID THE ENEMY" (all three phrases, conf >= 0.96)
  can: {'exit': ['exiting'], 'press': ['mean_to_iron', 'out_gay_people'],
        'space': ['separate_two_objects', 'separate_words', 'all_encompassing'],
        'start': ['shine_light'], 'enemy': ['die_horribly', 'holding_secret_weapon',
        'side_against']}
  a blank screen abstains (no line clears MIN_CONF); unknown words ("zzyzx qworp") are recorded
  unknown; no game id appears in any entry.
  VerbNet classes are present in `library/vocabulary.json` (609 classes) but are not yet joined
  into these rows -- that is the next link, not claimed here.

HONEST LIMITS: ConceptNet targets are noisy at the word level ("press -> mean_to_iron"), because a
word denotes many concepts and ties are deliberately not resolved; weights or a sense filter would
be a later, separate change. This is an instrument: it reads and proposes. It is NOT a capability
claim, and no board has yet been shown to change from it.

FIGURE CENSUS: Fig 1 per-slot residual A · Fig 6 ties kept A · Fig 9 filters not verdicts A ·
Fig 10 declared convention A · Fig 11 what acts on what A · Fig 12 vocabulary is not an atom A.
Strained: none.
