WATSON 95 — v2's failure and the v3 fix (2026-11-28)

v2 got past both earlier blocks: code dataset copied (1006 files, sha256 checked) and lineage
dataset copied (950 files, sha256 checked). It then failed at 135.6 s on an import check I had
carried over from the ARC notebook:

    import tether, arc_holdout
    File ".../arc_holdout.py", line 37, in <module>
      from arcengine import GameAction
    ModuleNotFoundError: No module named 'arcengine'

`arcengine` is the ARC competition's wheel and is not shipped by GARC. The check was never needed:
GARC's agent is `kaggle/gga_adapter.py`, which imports only numpy and PIL from the image. `tether.py`
itself imports no ARC-only module (the arc_* mentions are comments). Fixed to `import tether` alone.

Kaggle again refuses to overwrite a failed version, so the fix was published as a new kernel
`thezetaproject/tether-rsi-garc-agent-v3` v1 (RUNNING), with a detached submit watcher.

PATTERN WORTH CARRYING: two of the three failures were artefacts of copying the ARC notebook's
dataset cells into a different competition, not defects in the agent. Before reusing a cell, ask
what its assertion presumes about the habitat. Fig 11: the habitat decides what a mechanism can do.

No score yet. v1 and v2 are dead records, unsubmitted.
