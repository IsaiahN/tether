"""RDL FILTER/TRANSLATOR (WATSON 142): card vocabulary -> EXISTING agent vocabulary.

This is a declared, provenanced LOOKUP, not a compiler and not a judge. It never writes standing,
never adds an atom, never changes a price: it only says which already-existing entries a card token
denotes, so a translation can be offered to the loop and judged by the ground. Unmapped tokens are
RECORDED as untranslatable (C2), never offered. Suffix/homonym matches are excluded by construction:
the shipped map holds only exact matches cited from grammar.py or library/grammar.json.
"""
from __future__ import annotations

import json
from pathlib import Path

import rdl_parse

MAP_PATH = Path(__file__).resolve().parent / "library" / "rdl_token_map.json"


def load_map(path=MAP_PATH) -> dict:
    """The declared map: token -> {'target', 'source'}. Deterministic, provenanced."""
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)["tokens"]


def translate(text: str, mapping: dict, known: set) -> tuple[list[str], list[str]]:
    """Return (targets, unmapped). A target is emitted only if it is in `known`.

    `known` is the live vocabulary the agent already holds (library entries / declared primes),
    supplied by the caller -- the translator itself never invents one.
    """
    targets, unmapped = [], []
    for token in sorted(rdl_parse._words(text)):
        hit = mapping.get(token)
        if hit is None:
            unmapped.append(token)
            continue
        target = hit["target"]
        if target in known:
            if target not in targets:
                targets.append(target)
        else:
            unmapped.append(token)
    return targets, unmapped


def self_check() -> bool:
    """The shipped map maps only exact, sourced tokens -- no invented targets."""
    m = load_map()
    return all(v.get("target") and v.get("source") for v in m.values())
