"""Generate the GARC notebook: official starter skeleton + the two Tether datasets.

Never hand-edit the .ipynb: change this file and regenerate. Source of the interface cells is
`gga-starter-drex-max-decision-model` v3 (pinned 2026-11-27); the dataset cells come from
`kaggle/tether_b.ipynb` (the release that ran 2026-11-13). The Drex model is REPLACED by our own
CPU one-loop agent -- no LLM, no weights, no internet at decision time.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "kaggle" / "garc_agent.ipynb"

CELLS: list[tuple[str, str]] = []

CELLS.append(("markdown", """# Tether RSI — GARC Generalist Gaming Agent

The official starter's skeleton, with Drex Max replaced by the Tether one-loop agent.
It attaches **`tether-arc-agent-code`** (the agent) and **`tether-arc-agent-lineage`** (its memory),
plus the competition data. CPU only, no model weights, no internet at decision time.

One `Agent` plays all 32 games. Every decision is a receipt: the residual it read, the control it
picked from the game's own brief, and the effect the next frame showed. No game id, title or genre
reaches the agent.
"""))

CELLS.append(("code", """import json
import os
import subprocess
import sys
import time
from pathlib import Path

T0 = time.time()
INPUT = Path(os.environ.get('NB_INPUT', '/kaggle/input'))
WORK = Path(os.environ.get('NB_WORKING', '/kaggle/working'))
RERUN = bool(os.getenv('KAGGLE_IS_COMPETITION_RERUN'))
# Startup (installs, dataset checks, Agent.__init__) must fit in 15 minutes; one decision in 90 s.
STARTUP_S = float(os.environ.get('NB_STARTUP_S', 13 * 60))

# The official starter's harness discovery: GARC's kit holds Playwright, Chromium and the system debs.
harness = next(INPUT.rglob('gga/protocol.py')).parents[1]
kit = next(INPUT.rglob('kit/wheels')).parent
sys.path[:0] = [str(harness)]

chromium = subprocess.Popen(f'cp -r {kit}/browsers /tmp && chmod -R +x /tmp/browsers'
                            f' && dpkg -i {kit}/debs/*.deb > /dev/null 2>&1', shell=True)
subprocess.run(f'pip install -q --no-index --find-links {kit}/wheels playwright', shell=True, check=True)
subprocess.Popen(['Xvfb', ':99', '-screen', '0', '1920x1080x24'],
                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
os.environ.update(GGA_ROOT=str(harness), GGA_SEED='0', DISPLAY=':99',
                  PLAYWRIGHT_BROWSERS_PATH='/tmp/browsers', PYTHONDONTWRITEBYTECODE='1')
if chromium.wait():
    raise RuntimeError('Installing Chromium failed')
print('harness', harness, 'kit', kit, 'up in %.1f s' % (time.time() - T0))
"""))

CELLS.append(("code", """# The two Tether datasets, placed and checked exactly as the ARC release did.
import glob
import hashlib
import shutil
import zipfile

EMPTY = hashlib.sha256(b'').hexdigest()


def _place(ds, name, dst):
    assert not os.path.exists(dst), ('a copy already exists', dst)
    src = os.path.join(ds, name)
    if os.path.isdir(src):
        top = sorted(os.listdir(src))
        nested = top == [name] and os.path.isdir(os.path.join(src, name))
        shutil.copytree(os.path.join(src, name) if nested else src, dst)
        return 'folder, nested one level' if nested else 'folder'
    z = os.path.join(ds, name + '.zip')
    assert os.path.isfile(z), ('neither a folder nor a zip', name, sorted(os.listdir(ds)))
    tmp = dst + '.unzip'
    with zipfile.ZipFile(z) as zf:
        zf.extractall(tmp)
    top = os.listdir(tmp)
    os.replace(os.path.join(tmp, name) if top == [name] else tmp, dst)
    if os.path.isdir(tmp):
        os.rmdir(tmp)
    return 'zip'


def _missing(root, rows, what):
    made = []
    for h, rel in rows:
        p = os.path.join(root, rel)
        if h == EMPTY and not os.path.exists(p):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, 'wb'):
                pass
            made.append(rel)
    if made:
        print(what, 'empty files made again:', made)
    gone = [rel for _h, rel in rows if not os.path.isfile(os.path.join(root, rel))]
    assert not gone, (what, len(gone), 'manifest files missing', gone[:10])


def _dataset(marker, name, dst):
    found = sorted(set(glob.glob(str(INPUT / '*' / marker))
                       + glob.glob(str(INPUT / 'datasets' / '*' / '*' / marker))))
    assert len(found) <= 1, ('expected at most one ' + marker, found)
    if not found:
        return None
    ds = os.path.dirname(found[0])
    with open(found[0], encoding='utf-8') as fh:
        meta = json.load(fh)
    print(marker, ds, json.dumps(meta))
    how = _place(ds, name, dst)
    with open(os.path.join(ds, 'MANIFEST.sha256'), encoding='utf-8') as fh:
        rows = [ln.rstrip('\\n').split('  ', 1) for ln in fh if ln.strip()]
    def sha(rel):
        h = hashlib.sha256()
        with open(os.path.join(dst, rel), 'rb') as fh:
            for b in iter(lambda: fh.read(1 << 20), b''):
                h.update(b)
        return h.hexdigest()
    _missing(dst, rows, name)
    bad = [rel for h, rel in rows if sha(rel) != h]
    # the code marker counts 'files', the lineage marker counts 'names' -- one check, both maps
    expected = meta.get('files', meta.get('names'))
    assert len(rows) == expected and not bad, ('copy differs', len(rows), bad[:5])
    print(name, 'stored as', how, ':', len(rows), 'files, every sha256 equals the manifest')
    return dst


CODE = _dataset('TETHER_KAGGLE_DATASET.json', 'code', str(WORK / 'tether'))
LIN = _dataset('TETHER_KAGGLE_LINEAGE.json', 'lineage', str(WORK / 'lineage'))
assert CODE, 'tether-arc-agent-code is required'
# ARC's arc_holdout needs arcengine, which GARC does not ship; the adapter needs only numpy.
r = subprocess.run([sys.executable, '-B', '-c',
                    "import tether; print('agent imports ok')"],
                   cwd=CODE, capture_output=True, text=True)
print(r.stdout[-600:], r.stderr[-800:])
assert r.returncode == 0, 'the agent does not import'
"""))

CELLS.append(("markdown", """## The agent

`gga_adapter.py` ships in the code dataset. It returns plain `{tool, params}` dicts; here they
become `gga.protocol.Action`. The loop is the project's one loop: region-indexed residual →
choose among the controls the brief advertises → record the effect the next frame showed.
`sequence` carries a held key until the next decision, exactly as the starter does.
"""))

CELLS.append(("code", """# Load by file path: 'kaggle' is also the name of Kaggle's own SDK package on some images.
import importlib.util

from gga.protocol import Action

# the adapter is loaded from the attached code dataset, not from sys.path
_spec = importlib.util.spec_from_file_location('gga_adapter_local',
                                              os.path.join(CODE, 'kaggle', 'gga_adapter.py'))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
PixelAgent = _mod.PixelAgent

RECEIPTS = WORK / 'garc_receipts.jsonl'
# WATSON 100: the 25-turn flush recorded only the notebook's training pass, not the scorer's
# games. This ledger is written by EACH Agent instance on EVERY step to a literal working path,
# so the scorer's own process leaves per-game evidence in the kernel output. One row per decision,
# no game id or title -- only the game counter, which is a record field, never an input.
LEDGER = os.environ.get('TETHER_GARC_LEDGER', '/kaggle/working/garc_game_ledger.jsonl')
GAME_LEDGER = os.environ.get('TETHER_GARC_GAME_LEDGER', '1') == '1'


class Agent:
    \"\"\"The Tether one-loop agent on GARC's interface. No model, no game identity.\"\"\"

    def __init__(self):
        self.core = PixelAgent()
        self.thought_s = 0.0
        self.last_action = 'none'
        self.turns = 0

    def step(self, obs, tools):
        start = time.time()
        elapsed = getattr(obs, 'elapsed_s', 0.0)
        d = self.core.step(obs, tools)
        self.thought_s = time.time() - start
        self.turns += 1
        self.last_action = d['tool'] + ':' + str(d['reason']['key'])
        if GAME_LEDGER:
            last = self.core.receipts[-1] if self.core.receipts else {}
            row = {'game': self.core.game, 'turn': self.turns, 'elapsed_s': elapsed,
                   'act': d['tool'], 'key': d['reason']['key'],
                   'residual': d['reason']['residual'],
                   'credited': last.get('credited'), 'moved': last.get('moved'),
                   'baseline': last.get('baseline'), 'regions': last.get('regions')}
            try:
                with open(LEDGER, 'a', encoding='utf-8') as fh:
                    fh.write(json.dumps(row) + '\\n')
            except OSError:
                pass   # a record failure must never change a decision or end a game
        if self.turns % 25 == 0:
            with open(RECEIPTS, 'a', encoding='utf-8') as fh:
                for r in self.core.receipts[-25:]:
                    fh.write(json.dumps({'game': self.core.game, **r}) + '\\n')
        return Action(d['tool'], d['params'])


agent = Agent()
print('agent ready:', agent.core.keys, 'lineage:', LIN)
"""))

CELLS.append(("markdown", """## Learn from a sample game, then play one live

The four sample games are the only training games GARC distributes. A short pass on one of them
gives the agent real frame/action pairs before the submission serves it; a failure here can never
block serving. Local runs report no score — the game's own counter is the ground.
"""))

CELLS.append(("code", """from gga.game import Game

TRAIN_SECONDS = float(os.environ.get('NB_TRAIN_S', 20))
PLAY_SECONDS = float(os.environ.get('NB_PLAY_S', 15))
GAME = os.environ.get('NB_GAME', 'off_line')


def play(game_name, seconds, live_agent):
    g = Game(game_name, video_dir=str(WORK))
    g.initialize({'minutes': seconds / 60})
    tools = g.tools()
    turns, refused = 0, []
    while not g.is_terminal() and turns < max(1, int(seconds * 5)):
        obs = g.get_observation()
        action = live_agent.step(obs, tools)
        result = g.handle_tool(action.tool, action.params)
        turns += 1
        if not result['ok'] and not g.is_terminal():
            refused.append(result.get('error'))
    g.stop()
    return turns, refused


if RERUN or os.environ.get('NB_TRAIN', '1') == '1':
    try:
        t, bad = play(GAME, TRAIN_SECONDS, agent)
        print('training game', GAME, t, 'turns,', len(bad), 'refused', bad[:2])
        print('affordance table:', dict(list(agent.core.aff.items())[:8]))
    except Exception as e:
        print('training pass failed (serving continues):', type(e).__name__, str(e)[:300])
"""))

CELLS.append(("markdown", """## Submit

The last cell is unconditional, as the Data tab requires: it writes `/kaggle/working/agent.py`
and starts the server. In a personal run the server writes a placeholder submission file.
"""))

CELLS.append(("code", """from kaggle_evaluation.gga.gga_inference_server import GGAInferenceServer

Path('/kaggle/working/agent.py').write_text('from __main__ import Agent\\n')
GGAInferenceServer().run()
"""))


def main() -> int:
    nb = {
        "cells": [
            {"cell_type": ty, "metadata": {}, "source": [ln + "\n" for ln in src.split("\n")[:-1]],
             **({"execution_count": None, "outputs": []} if ty == "code" else {})}
            for ty, src in CELLS
        ],
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.11"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    OUT.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {OUT} ({len(CELLS)} cells)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
