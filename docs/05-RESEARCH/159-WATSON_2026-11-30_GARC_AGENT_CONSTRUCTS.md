WATSON 159 — the same Agent constructs on the GARC habitat

USER, 2026-11-30: "gga_adapter.py shouldnt be a brain it just interprets what the agent thought in
terms of intent into actions that the board accepts ... as long as its only doing that, then the
interface can stay" and "anything beyond that must be compositionally added to the library" and
"the agents brain is its library".

MEASURED (this session): `tether.Agent(GARCWorld(...), gamma.Gamma(world.atoms(), game=...),
Config(), Ledger(None))` CONSTRUCTS: output "CONSTRUCTED Agent iface Interface atoms 84". The real
Agent, the real `interface.Interface` (it is habitat-agnostic -- it holds no world and takes `env`
as an argument), and the real 84-atom grammar from `arc_predict.predict()` ->
`arc_atoms.three_spaces`.

WHAT WAS ADDED to `garc_world.py` (the env protocol, each a declared reading, no invented meaning):
  alphabet()        per slot, the observed range + 1 (min 2). The size is the domain's; a larger
                    alphabet lengthens a code and can never hide a value.
  attribute_of()    slot -> its attribute (the habitat's own naming convention).
  locus_masks()     each tracked object's cells.
  derived()         {} -- no pair slots in this habitat yet.
  derive()          the state itself (nothing derived).
  transform()       None -- a READING; the loop records channel_closed.
  objective()       "ALL(BECOME(game, continued))", 0.0 -- no level or score reaches the agent,
                    so progress is an honest zero.
  arrival_resolve() [] -- the ARC arrival machinery is not ported; recorded, not invented.

WHAT REMAINS BEFORE `gga_adapter.py` is reduced or deleted (the user's standard: it may stay ONLY
as intent -> tool translation):
  1. a live GARC observation fed through `see()` inside the Agent's step (the send door wired to
     the gga tools);
  2. a local unified run that passes where the adapter passed;
  3. then delete the adapter's decision logic (controls_keys, rank/method carry, click grid) and
     keep only the gateway plumbing -- anything past translation goes into the LIBRARY as a
     composition, never into the interface.
The backup is at C:\TETHER_RUNS\BACKUP\gga_adapter_2026-12-15.py (17,526 B), outside the repo.

NO CAPABILITY CLAIM: constructing an agent is wiring, not capability (Fig 11: a synthetic solve
proves wiring and never capability). No submission was made; the 2-pending cap is untouched.
