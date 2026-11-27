WATSON 86 — routine schema generalization already exists (2026-11-26)

Isaiah asked to "generalize a settled routine to a schema when it's shelved" (settle-only), as the
fix for chunked routines not transferring across games. I started to build it, then checked the
write sites and found the mechanism already present. Recorded; the duplicate was reverted.

WHAT EXISTS (verified at the write sites):
- tether.py:14517-14519: a routine that DONE-settles (why==Rt.DONE and _routine_acts>0) is appended
  to self.routines -- the settle-only shelf gate Isaiah specified.
- tether.py:16537 _routine_form(r): converts a settled routine into a KIND FORM -- object names are
  replaced by their kind (obj -> ["@kind", repr(self._kind(obj))]), guards by _kind_key. This IS
  generalization to a schema, and it is more precise than replacing ids with {o}: it keeps the
  object's TYPE, which is what transfers. Call/Let/repeats that mean nothing on another board are
  refused (None), which is the correct membrane.
- tether.py:16571 routines_by_kind(): the settled routines as kind-form rows; 16582 _carry_routines_in
  carries them in the lineage; 16590 _bind_form re-binds them per level. So the schema crosses games.
- routine.py:186 Call reaches a named shelf so a program is reusable by name.

CONCLUSION: the requested build is already there. The routines formed during the chunking watch
(4 routines, 3 routine_end) were kind-formed and carried. So "routines don't transfer because they're
object-bound" is also wrong -- they are kind-formed on the way into the lineage. The real reason the
chunking sweep showed no held-out effect is elsewhere, and is a ground question, not a missing
mechanism.

This is the FOURTH time in this thread that "build X" resolved to "X exists": count atoms (85), the
image route (72), the tacit card (74), now the routine schema. The derive-first lesson is confirmed
again: check the write site before building, because the thing is already in the repo.

No code kept; the generalize() draft was reverted and routine.py is byte-identical to HEAD. No agent
decision changed. FIGURE CENSUS: Fig 4 (methods cross, recordings do not). Strained: none.
