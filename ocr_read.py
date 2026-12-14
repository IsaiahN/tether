"""READ WORDS OFF A SCREEN (WATSON 150): pixels -> text lines -> the concept chain.

A real OCR front end (SumoOCR: ONNX Runtime, CPU, 1.8 MB of models, no PyTorch), kept behind a
lazy import so no module on the agent path pays for it unless it is used. It abstains below a
DECLARED confidence rather than guessing, and it returns text with its boxes -- never a game id
or a meaning. `brief_read` turns the words into candidate intentions through the library and
ConceptNet, and the ordinary bet decides what to do with them.

    OCR MIN CONFIDENCE is a declared convention (Fig 10): low confidence is recorded as abstained,
    not dropped silently.
"""
from __future__ import annotations

MIN_CONF = 0.5
_ENGINE = [None]


def _engine():
    if _ENGINE[0] is None:
        from sumoocr import SumoOCR          # lazy: only a caller that reads text pays
        _ENGINE[0] = SumoOCR()
    return _ENGINE[0]


def lines(image, min_conf: float = MIN_CONF) -> tuple[list[dict], list[dict]]:
    """(read, abstained). Each is a list of {text, conf, box}. `image` is a path or an array."""
    read, abstained = [], []
    for line in _engine()(image):
        row = {"text": str(getattr(line, "text", "")),
               "conf": float(getattr(line, "conf", 0.0) or 0.0),
               "box": getattr(line, "box", None)}
        (read if row["conf"] >= min_conf and row["text"].strip() else abstained).append(row)
    return read, abstained


def text_of(image, min_conf: float = MIN_CONF) -> str:
    """The screen's words as one string, reading order as the engine returns it."""
    read, _abstained = lines(image, min_conf)
    return " ".join(r["text"] for r in read)
