"""WATSON 170: the notebook startup binds the vendored OCR runtime when the vendor
dataset is attached, and abstains cleanly when it is not.

  V1  notebook cells carry the vendor block: marker dataset, sys.path insert, offline
      wheel install (--no-index --no-deps), guarded so absence changes nothing
  V2  run_local mounts a vendor dataset (--vendor-ds), like the lineage dataset
Must fail before the change: neither the block nor the flag exists.
    python tests/test_garc_vendor.py
"""
from __future__ import annotations

import json
import os
import sys

sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main() -> int:
    with open(os.path.join(ROOT, "kaggle", "garc_agent.ipynb"), encoding="utf-8") as fh:
        nb = json.load(fh)
    cells = "\n".join("".join(c.get("source", [])) for c in nb["cells"]
                      if c.get("cell_type") == "code")
    assert "TETHER_VENDOR.json" in cells, "notebook never looks for the vendor dataset"   # V1
    assert "--no-index" in cells and "--no-deps" in cells, "wheel install is not offline/no-deps"
    assert "onnxruntime" in cells and "sys.path.insert(0, VENDOR)" in cells

    with open(os.path.join(ROOT, "kaggle", "run_local.py"), encoding="utf-8") as fh:
        run_local = fh.read()
    assert "--vendor-ds" in run_local, "run_local cannot mount the vendor dataset"        # V2
    print("vendor gate ok: notebook binds vendor dataset, run_local mounts it")
    return 0


def test_garc_vendor() -> None:
    assert main() == 0


if __name__ == "__main__":
    raise SystemExit(main())
