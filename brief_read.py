"""READ THE BRIEF AS INTENTIONS (WATSON 150): words -> concepts -> what they can do.

The game's own words (the brief text, or text read off the screen by a future OCR front end) are
resolved through the two declared sources we already hold, never a hand-written lexicon:
  - `library/word_map.json` `synonym_index`: a word -> the library entries it denotes;
  - `library/relations.json` `edges`: a concept -> ConceptNet's IsA / HasProperty / CapableOf /
    UsedFor / ReceivesAction targets (VerbNet classes are in `library/vocabulary.json`).
Ties are KEPT (a word may denote many things), every reading names its source, and an unknown word
is recorded as unknown rather than dropped silently. Nothing here knows a game's id, title or
genre, and nothing writes standing: this produces candidate intentions for the ordinary bet.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

_LIB = Path(__file__).resolve().parent / "library"
_ACTION_REL = ("CapableOf", "UsedFor", "ReceivesAction", "HasProperty", "IsA")
_STOP = frozenset(("the", "a", "an", "to", "of", "and", "or", "for", "in", "on", "with", "is",
                   "are", "it", "its", "you", "your", "this", "that", "then", "if", "be", "by",
                   "from", "as", "at", "not", "no", "when", "while", "every", "each", "any", "all"))


def _words(text: str) -> list[str]:
    return [w for w in re.findall(r"[a-z][a-z'-]+", str(text).lower()) if w not in _STOP]


def _stem(w: str) -> str:
    for suf, rep in (("ies", "y"), ("es", ""), ("s", "")):
        if w.endswith(suf) and len(w) > len(suf) + 2:
            return w[: -len(suf)] + rep
    return w


def load(dirs: Path = _LIB) -> tuple[dict, dict, dict]:
    """(synonym_index, edges, vocabulary). Read once by the caller and passed in; deterministic.
    `vocabulary` is word -> {"n"/"v"/"a"/"r": [WordNet lexnames]} (VerbNet classes ride the same
    file), so a token's part of speech is a declared lookup, never a guess from its ending."""
    with open(dirs / "word_map.json", encoding="utf-8") as fh:
        si = json.load(fh).get("synonym_index") or {}
    with open(dirs / "relations.json", encoding="utf-8") as fh:
        edges = json.load(fh).get("edges") or {}
    with open(dirs / "vocabulary.json", encoding="utf-8") as fh:
        vocabulary = json.load(fh).get("vocabulary") or {}
    return si, edges, vocabulary


def sentence_model(text: str, synonym_index: dict, edges: dict, vocabulary: dict,
                   nsm: dict | None = None) -> dict:
    """NSM segments the sentence, then each element is pushed through the nets.

    A token's ROLE comes from the NSM grammar (`nsm_parse`), its PART OF SPEECH from
    `vocabulary`, its library entries from `word_map`, and its ConceptNet targets from
    `relations` -- FILTERED by role (a THING keeps what it IS; an ACTION keeps what it CAN DO),
    so a bare word can no longer contribute every sense it has. Ties are kept, unknowns are
    recorded, and nothing is chosen: this is the model of the sentence, not a decision.
    """
    import nsm_parse

    def pos_of(word: str):
        return (vocabulary.get(word) or vocabulary.get(_stem(word)) or {})

    roles = nsm_parse.parse(text, nsm, pos_of=pos_of)
    model: dict = {"tokens": [], "predicate": [], "argument": [], "function": [], "unknown": []}
    for role, word in roles:
        key = word if (word in synonym_index or word in edges or word in vocabulary) \
            else _stem(word)
        pos = sorted((vocabulary.get(key) or {}).keys())
        entries = [e.get("entry") for e in (synonym_index.get(key) or []) if e.get("entry")]
        allowed = nsm_parse.allowed_relations(role)
        cn = [{"relation": x.get("relation"), "target": x.get("target")}
              for x in (edges.get(key) or [])
              if x.get("relation") in _ACTION_REL and (allowed is None
                                                      or x.get("relation") in allowed)]
        if role == "ACTION":
            category = "predicate"
        elif role == "THING":
            category = "argument"
        elif role in ("DETERMINER", "MODAL", "CONNECTIVE", "PURPOSE") or role in \
                ("SUBSTANTIVES", "RELATIONAL SUBSTANTIVES"):
            category = "function"
        else:
            category = "unknown"
        row = {"word": word, "key": key, "role": role, "category": category, "pos": pos,
               "entries": entries[:4], "conceptnet": cn[:4],
               "source": ("library" if entries else "") + ("+conceptnet" if cn else "")}
        model["tokens"].append(row)
        (model["predicate"] if category == "predicate" else
         model["argument"] if category == "argument" else
         model["function"] if category == "function" else model["unknown"]).append(row)
    return model


def read(text: str, synonym_index: dict, edges: dict, limit: int = 4) -> list[dict]:
    """One row per content word: what it denotes in the library, and what ConceptNet says it can
    do. A word with neither is `unknown: True` -- recorded, never invented."""
    rows = []
    for w in _words(text):
        key = w if w in synonym_index or w in edges else _stem(w)
        entries = [e.get("entry") for e in (synonym_index.get(key) or []) if e.get("entry")]
        cn = [{k: x.get(k) for k in ("relation", "target")}
              for x in (edges.get(key) or []) if x.get("relation") in _ACTION_REL][:limit]
        rows.append({"word": w, "key": key,
                     "entries": entries[:limit], "conceptnet": cn,
                     "unknown": not entries and not cn,
                     "source": ("library" if entries else "") +
                               ("+conceptnet" if cn else "")})
    return rows


def intentions(rows: list[dict]) -> dict:
    """The candidate intentions the brief states: what may be DONE to each concept, kept apart
    from what it IS. Ties stay as lists; nothing is chosen here."""
    do: dict[str, list] = {}
    is_a: dict[str, list] = {}
    for r in rows:
        for c in r["conceptnet"]:
            bucket = is_a if c["relation"] == "IsA" else do
            bucket.setdefault(r["key"], [])
            if c["target"] not in bucket[r["key"]]:
                bucket[r["key"]].append(c["target"])
    return {"can": do, "is": is_a,
            "unknown": [r["word"] for r in rows if r["unknown"]]}
