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


def load(dirs: Path = _LIB) -> tuple[dict, dict]:
    """(synonym_index, edges). Read once by the caller and passed in; deterministic."""
    with open(dirs / "word_map.json", encoding="utf-8") as fh:
        si = json.load(fh).get("synonym_index") or {}
    with open(dirs / "relations.json", encoding="utf-8") as fh:
        edges = json.load(fh).get("edges") or {}
    return si, edges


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
