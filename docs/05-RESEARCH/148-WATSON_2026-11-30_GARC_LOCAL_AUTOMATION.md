WATSON 148 — running GARC locally, and what the agent does when it plays

WHY: the user asked for an automation that keeps TESTING and RUNNING GARC so the agent learns by
contact. Before automating, the command had to be verified (never automate an unverified command).

WHAT WAS REPAIRED IN `kaggle/run_local.py` (each a real local-vs-Kaggle mismatch, read from the log):
  1. the competition data was never mounted into the notebook's INPUT, so cell 0's
     `next(INPUT.rglob('gga/protocol.py'))` raised StopIteration -> a junction reproduces the
     separate input dataset Kaggle provides.
  2. the notebook runs Linux commands (`cp`, `chmod`, `dpkg`, `Xvfb`, bare `pip`) -> .cmd shims,
     a compiled no-op `Xvfb.exe` (a Popen cannot run a .cmd), the venv's `pip` first on PATH, and
     `/tmp/browsers` junctioned to the real Playwright browsers.
  3. `Path('/kaggle/working/agent.py')` -> a junction C:\kaggle\working to the run's working dir.
  4. `from __main__ import Agent` -> on Kaggle the notebook IS __main__; locally the cells run in
     their own namespace, so names are published to the real __main__ before each cell.
  Missing venv packages were installed (grpc_tools, pandas, polars, opentelemetry) -- environment,
  not code.

WHAT THE AGENT ACTUALLY DID (measured, `runs/garc_auto/work14`, off_line, 99 turns, 0 refused):
  affordance table {(1,'Space'): tried 1 moved 0, (1,'ArrowLeft'): tried 81 moved 6,
  (1,'ArrowRight'): tried 1 moved 0, (1,'ArrowUp'): tried 14 moved 1, (1,'ArrowDown'): tried 1 moved 0}
  It plays, it discriminates (left moves, space does not), and it concentrates on the control that
  moves the board. That is contact behaviour, NOT a score: the local score readers are withheld.

KNOWN LOCAL LIMIT: cell 4 (the evaluation server) hangs on this host -- the gateway is up but the
server never connects. Excluded from the automation (`--cells 4 --no-rerun`); recorded rather than
papered over.

AUTOMATION: `GARC local contact run (every 6h)` runs C:\TETHER_RUNS\garc_auto.ps1 at 0 */6 * * *,
appending one summary line and carrying kind-level method rates between runs
(TETHER_GARC_METHODS_PATH, WATSON 147: {"activate": {...}, "arrow": {"moved": 7, "tried": 73}}).
No game id, position or brief is ever written. Each run exits 0 in ~1 minute.

NO CAPABILITY CLAIM: this is a contact test with a saved head start. Whether it helps is for the
ground on the next scored run, never for this record.
