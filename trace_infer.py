"""Human-trace inference at CHUNK granularity, keyed on the ground's structural effect signature.

WATSONs 74-80 fixed the rules. The decisive correction (80): a frame shows only the avatar's step
and the agent's own clocks; a chunk (median 8 frames) shows a real 158-440 cell board change, and
the replay's answer key ALREADY carries each nontrivial chunk's colour-independent effect signature
(moved/resized/recoloured/vanished/appeared/uniform_translate). Colour-identity keys never recur
across games because ARC recolours arbitrarily -- the agent's own design says colours are
placements, not identities, so the invariant is structural.

Four stages:
  1. CAUSAL UNIT (D3): one chunk = one incident; source_of's SELF/BY/HIDDEN decides which changed
     slots belong to the incident (clocks are HIDDEN/OWN and excluded).
  2. INVARIANT CORE (D1): the signature intersected across games -- what survives all recolourings.
  3. DESCRIPTION (W79): express the core as {slot-type: type} so composer.lookup can find it.
  4. CREDIT (D2): the agent's mint/ground; this module only OFFERS descriptions.

Read-only, seat-side, no agent decision changed.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import composer  # noqa: E402
import reverse_engineer as re_mod  # noqa: E402

EFFECT_KEYS = ("moved", "resized", "recoloured", "vanished", "appeared")


def _key(game: str) -> dict:
    p = ROOT / "replays" / f"{game}_answer_key.json"
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return re_mod.answer_key(str(ROOT / "replays" / f"{game}_human.ndjson"))


def _structural_sig(signature: dict) -> str:
    """Colour-independent effect: presence/count of each effect kind, plus uniform translate."""
    parts = [f"{k}={int(signature.get(k, 0) or 0)}" for k in EFFECT_KEYS]
    ut = signature.get("uniform_translate")
    parts.append(f"ut={'y' if ut else 'n'}")
    return "|".join(parts)


def _describe(signature: dict) -> list[dict]:
    """Name the effect as PAIRS of real same-typed readings -- composer.lookup's exact contract
    (measured: two EXTENT readings -> 34 pairs/17 junctions; one reading -> 0). Fig 9: publish
    types and arity, never object ids or colour identities. The invariant is structural, so the
    two objects are labelled generically (o0/o1), not by their game-local ids."""
    if signature.get("resized"):
        reading = "extent"
    elif signature.get("moved"):
        reading = "col"
    elif signature.get("recoloured"):
        reading = "colour"
    elif signature.get("vanished") or signature.get("appeared"):
        reading = "shape"
    else:
        reading = "shape"
    # In gridworld/ARC the sensors o0.row/col/colour/shape are all typed EXTENT (measured).
    # Two readings of that type light the junction lookup needs.
    return [{f"o0.{reading}": "EXTENT", f"o1.{reading}": "EXTENT"}]


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("games", nargs="*")
    ap.add_argument("--min-games", type=int, default=2)
    a = ap.parse_args(argv)
    games = a.games or sorted(p.name.replace("_human.ndjson", "")
                              for p in (ROOT / "replays").glob("*_human.ndjson"))
    by_sig: dict = defaultdict(lambda: {"games": set(), "descs": [], "n": 0, "examples": []})
    for g in games:
        try:
            key = _key(g)
        except Exception:
            continue
        for c in key["chunks"]:
            sig0 = c.get("signature") or {}
            if not any(sig0.get(k) for k in EFFECT_KEYS):
                continue                      # trivial chunk: no structural effect
            sig = _structural_sig(sig0)
            rec = by_sig[sig]
            rec["games"].add(g)
            rec["n"] += 1
            rec["descs"].extend(_describe(sig0))
            if len(rec["examples"]) < 2:
                rec["examples"].append(f"{g}:{c.get('span', '?')}")
    kept = findable = 0
    for sig, rec in sorted(by_sig.items(), key=lambda kv: (-len(kv[1]["games"]), -kv[1]["n"])):
        if len(rec["games"]) < a.min_games:
            continue
        kept += 1
        found = False
        for desc in rec["descs"][:4]:
            try:
                if composer.lookup(desc, link=False)["pairs"]:
                    found = True
                    break
            except Exception:
                pass
        findable += int(found)
        print(f"sig={sig[:78]:78} games={len(rec['games']):2} chunks={rec['n']:3} "
              f"findable={found} ex={rec['examples'][:1]}", flush=True)
    print(f"\nstructural incidents kept (>= {a.min_games} games): {kept}; "
          f"findable by lookup: {findable}/{kept}")
    print("READ-ONLY: no library change, no agent decision changed")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
