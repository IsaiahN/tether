"""NSM GRAMMAR AS A FILTER (WATSON 151): segment words into roles before choosing senses.

The NSM vocabulary is declared data (`library/grammar.json` `frames_nsm`): substantives,
determiners, quantifiers, evaluators, descriptors, mental predicates, speech, actions, existence,
connectives. This module reads that vocabulary and assigns every token a ROLE by a declared
state machine -- never by guessing a meaning:

    after a DETERMINER (the, a, this, some, every ...)  -> THING
    after "to" / a MODAL (can, cannot, must)             -> ACTION (a purpose or a predicate)
    line-initial content word                           -> ACTION (an imperative)
    after an ACTION, without a new operator             -> THING (its object)
    an NSM word                                         -> its own declared category
    anything else                                       -> UNKNOWN (recorded, never invented)

The role FILTERS which relations a concept may contribute (Fig 9 :60: a filter for the budget,
never a verdict): a THING keeps what it IS (IsA, HasProperty); an ACTION keeps what it CAN DO or is
FOR (CapableOf, UsedFor, ReceivesAction). The ground still decides whether any of it holds.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

_GRAMMAR = Path(__file__).resolve().parent / "library" / "grammar.json"

_DET = frozenset(("the", "a", "an", "this", "that", "these", "those", "some", "all", "every",
                  "each", "any", "my", "your", "its", "their", "our"))
_MODAL = frozenset(("can", "cannot", "must", "may", "might", "will", "would", "should"))
_TO = frozenset(("to",))
_CONN = frozenset(("and", "or", "if", "because", "not", "maybe", "like", "when", "where",
                   "after", "before", "while", "then", "but"))

THING_REL = ("IsA", "HasProperty")
ACTION_REL = ("CapableOf", "UsedFor", "ReceivesAction")


def nsm_vocabulary(path: Path = _GRAMMAR) -> dict[str, str]:
    """NSM lexeme (lowercase) -> its declared category, from grammar.json."""
    with open(path, encoding="utf-8") as fh:
        full = (json.load(fh).get("frames_nsm") or {}).get("primes_full") or {}
    out: dict[str, str] = {}
    for cat, words in full.items():
        for w in words:
            for part in re.split(r"[/()]", str(w).lower()):
                part = part.strip().replace("be somewhere", "be").replace("'", "")
                if part:
                    out.setdefault(part, cat)
    return out


def parse(text: str, nsm: dict[str, str] | None = None,
          pos_of=None) -> list[tuple[str, str]]:
    """[(role, word)] in reading order, one row per token. Roles: THING, ACTION, DETERMINER,
    MODAL, CONNECTIVE, PURPOSE, the NSM categories, UNKNOWN.

    `pos_of(word) -> iterable of 'n'/'v'/'a'/'r'` is the DECLARED part of speech from the
    vocabulary. It corrects the state machine where position alone is ambiguous: a token that is
    verb-only is never a THING (so "EXIT PRESS" reads as two imperatives, not a verb and its
    object), and a noun-only token after an ACTION is a THING even if a connective intervened.
    """
    nsm = nsm if nsm is not None else nsm_vocabulary()

    def pos(w: str) -> set:
        # only WordNet's part-of-speech letters: the vocabulary also carries 'vn' (VerbNet).
        p = set(pos_of(w) or ()) if pos_of is not None else set()
        return p & {"n", "v", "a", "r"}

    words = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z'-]*", str(text))]

    def next_is_content(i: int) -> bool:
        """The next token is not a determiner / connective / NSM operator: so this one heads a
        phrase rather than being its object."""
        if i + 1 >= len(words):
            return True
        n = words[i + 1]
        return not (n in _DET or n in _CONN or n in _TO or n in _MODAL or n in nsm)

    rows: list[tuple[str, str]] = []
    expect = "START"
    for i, w in enumerate(words):
        cat = nsm.get(w)
        if w in _DET:
            role = "DETERMINER"
            expect = "THING"
        elif w in _TO:
            role = "PURPOSE"
            expect = "ACTION"
        elif w in _MODAL:
            role = "MODAL"
            expect = "ACTION"
        elif w in _CONN:
            role = "CONNECTIVE"
            expect = "ANY"
        elif cat:
            role = cat.upper()
            expect = "THING" if role in ("SUBSTANTIVES", "RELATIONAL SUBSTANTIVES") else "ANY"
        elif expect == "THING" and "v" in pos(w) and (next_is_content(i) or pos(w) == {"v"}):
            role = "ACTION"          # a new imperative, not the object of the last one
            expect = "THING"
        elif expect == "THING":
            role = "THING"
            expect = "ANY"
        elif expect == "ACTION" or expect == "START":
            role = "ACTION"
            expect = "THING"
        else:
            role = "THING" if rows and rows[-1][0] == "ACTION" else "UNKNOWN"
            expect = "ANY"
        rows.append((role, w))
    return rows


def allowed_relations(role: str) -> tuple[str, ...] | None:
    """The relations a token in this role may contribute; None means all (the role is unknown,
    so the filter abstains rather than cutting)."""
    if role == "THING":
        return THING_REL
    if role == "ACTION":
        return ACTION_REL
    return None
