WATSON 178 — Q2 phase A: perception bound + screen.starter (pre-reg and outcome)

STUCK AT: the perception step in GARCWorld -- a full-resolution JPEG frame decomposed into
645,073 slots (timing script, real frame) with a 45,693 s close step; synthetic noisy frame
45,928 slots (test U7 RED). No choose entry can matter until presented slots are bounded.

PERCEIVE (per slot): slot explosion is per-object fragmentation from unquantized colour
noise/gradients at 640x640 -- the ARC decomposition was built for <=30x30 boards.
ROUTE: broken-mechanism at the habitat seam (the instrument returns a reading that fails
to resolve at this scale); INWARD -- extend the held instrument over held atoms, no import.
MINT: phi = quantize(colours, 32-wide bands) then centre-sample every 4th pixel, bonded to
the unchanged _Colours table + Objects decomposition. Guards (product): support -- the
645,073-slot / 45,693 s measurements are real; reachability -- composes from held atoms
(screen_grid, _Colours, Objects) only; novelty -- no bound existed. Acceptance: stating the
coarsening (two constants: band 32, stride 4, both derived from the measured frame: 640px
board -> <=160x160 cells, <=512 quantized colours) against the confusion removed (unbounded
slots -> 728 on the RED frame).
STARTER (same change, perception only): ocr_read.parse_starter over the reader text,
published as screen.starter = index+1 over the advertised actions (0 = none named). The
world publishes; whether the core uses it is the loop's business, never the world's.

PANEL PRECONDITION: a noisy gradient JPEG frame (seeded, quality=55) -- the same frame
class that exploded. TREATMENT-EXECUTED: U7 slot count + U8 starter value in
tests/test_garc_unified.py, run RED first (45,928 slots), then GREEN.
REFUTER: slots >= 5,000 on that frame after coarsening, or screen.starter absent/wrong --
either banks the phase as failed and reverts.

OUTCOME (this commit): U7 728 slots present in 0.01 s (was 45,928 and slow enough to
background); U8 screen.starter=5 for Space over the test action list; test_garc_world and
the unified synthetic pilot still pass; ruff clean.
PHASE B (open, next Q2 tick): a proper core choose entry (the _step_body pre-choose phases
on the presented frame, replacing the runner's bare choose() call) proven CLOSED-LOOP on a
live local game -- the unified agent starting the game under its own presses. Playback/
replay evidence does not count for this (user ruling, 2026-12-18: playback is not transfer;
transfer is methods/library composition crossing into live situations).
