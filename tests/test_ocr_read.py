"""SCREEN TEXT -> INTENTIONS (WATSON 150): OCR reads the words, the declared sources read them.

  O1  a rendered game-style screen reads back its phrases (SUMOCR on, the real engine)
  O2  a blank screen abstains: no line clears the declared confidence, none is invented
  O3  the words chain into brief_read: library entries and ConceptNet actions, ties kept
  O4  nothing in the chain is a game id, and an unknown word is recorded, not dropped

Needs sumoocr installed (ONNX, CPU). Seconds.
    python tests/test_ocr_read.py
"""
from __future__ import annotations

import os
import sys

os.environ["TETHER_AGENT_SEED"] = "0"

import _repo  # noqa: F401,E402

sys.dont_write_bytecode = True

from PIL import Image, ImageDraw, ImageFont  # noqa: E402

import brief_read  # noqa: E402
import ocr_read  # noqa: E402


def screen(lines: list[str]) -> Image.Image:
    img = Image.new("RGB", (480, 40 + 46 * len(lines)), (20, 20, 30))
    d = ImageDraw.Draw(img)
    try:
        f = ImageFont.truetype("arial.ttf", 28)
    except OSError:
        f = ImageFont.load_default(size=28)
    for i, t in enumerate(lines):
        d.text((16, 14 + 46 * i), t, fill=(240, 240, 240), font=f)
    return img


def main() -> int:
    img = screen(["EXIT", "PRESS SPACE TO START", "AVOID THE ENEMY"])
    text = ocr_read.text_of(img)                                    # O1
    up = text.upper()
    assert "EXIT" in up and "SPACE" in up and "ENEMY" in up, text

    blank_read, blank_abstained = ocr_read.lines(screen(["   "]))   # O2
    assert not blank_read, blank_read

    si, edges, vocab = brief_read.load()                           # O3
    rows = brief_read.read(text, si, edges)
    got = brief_read.intentions(rows)
    model = brief_read.sentence_model(text, si, edges, vocab)      # O5
    pred = {r["word"] for r in model["predicate"]}
    arg = {r["word"] for r in model["argument"]}
    assert {"avoid", "press"} <= pred, pred
    assert "enemy" in arg, arg
    assert all(r["pos"] for r in model["tokens"] if r["word"] in ("exit", "enemy", "space")), (
        "a part of speech was not resolved", model["tokens"])
    unfiltered = [x for x in (edges.get("press") or []) if x.get("relation") in
                  ("CapableOf", "UsedFor", "ReceivesAction", "HasProperty", "IsA")]
    filtered = next(r for r in model["predicate"] if r["word"] == "press")["conceptnet"]
    assert len(filtered) <= len(unfiltered), "the role filter widened the sense set"
    assert any(r["entries"] for r in rows), "no library entry from the screen's words"
    assert any(v for v in got["can"].values()), "no ConceptNet action from the screen's words"
    assert any(len(v) > 1 for v in got["can"].values()), "ties were resolved away"

    for r in rows:                                                 # O4
        for e in r["entries"]:
            assert not any(c.isdigit() for c in e.split("|")[0]), e
    unknown_rows = brief_read.read("zzyzx qworp", si, edges)
    assert all(r["unknown"] for r in unknown_rows), unknown_rows

    print(f"OCR: {text!r}")
    print(f"can: { {k: v[:3] for k, v in got['can'].items()} }")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
