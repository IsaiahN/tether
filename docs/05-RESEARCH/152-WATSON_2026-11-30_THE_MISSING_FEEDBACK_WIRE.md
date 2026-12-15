WATSON 152 — watching the agent play: the bet is right, and nothing feeds it back

USER, 2026-11-30: "84 demotes sounds like the problem have you investigated why the agent is
failing? have you recorded the agent playing or tried playing yourself to see what its getting
wrong" and "it will help you fix the architecture (not by giving it the answer, but by fixing the
wiring)".

FIRST, A CORRECTION: the 89 settles / 84 demotes came from the POOLED FEEDER RUN, not from this
session's ls20 probe. In `runs/rdl_probe/rdl_ls20_translate2.jsonl` there is ONE `family_demoted`
row and both counterfactual counters (`demoted_would_have_been_right`, `demoted_stayed_wrong`) are
0. Demotion was not the dominant failure there, and I should not have quoted it as if it were.

WHAT THE AGENT'S OWN LEDGER SHOWS (ls20, 12 cycles, 8,909 rows, default arms):
  - it DOES predict before acting: 1,680 `bet` rows with a `predicted` value; 1,567 agree with
    the next frame's `actual`, 113 do not (93% correct). The model of the world is not the problem.
  - actions chosen: ACTION1 1070, ACTION2 478, ACTION3 372, ACTION4 185 -- no single-action
    monopoly.
  - `can_crossing` 129: items do move NOT_FOUND -> CAN ("movable and routable").
  - BUT every one of the 2,077 `resolution` rows has `how: cap` and **`fed: []`**.

THE WIRING DEFECT, at the write sites:
  - `tether.py:6609-6626` `_resolve_signals` writes `fed` as the REPEAT rows after the bet whose
    reading names the bet's term. Its own docstring: "no row in this code names the term an action
    was chosen through: choose() picks the action before the utterance names the bound term".
  - `tether.py:32152-32163` builds those rows only for `by` in ("discriminate:goal", "routine") --
    but this run's presses were selected by witnesses (21), ground (12), learning (10),
    discriminate:goal (5), frontier (4), system0 (4), draw (4). Most presses never name a term.
  - `IFace.Realisation(action, coord)` (`tether.py:18056`) carries NO term, and `_intent_now` is an
    `IFace.Intent` (kind/subject), not a library term name. So `getattr(_r, "term", None)` is
    always None on those paths.

ATTEMPTED FIX AND ITS REFUTER (withdrawn): I widened the producer at :32152 to record the route for
every press with a `_last_real`. Re-ran the same probe (9,146 rows): **`fed` still empty on 2,114
of 2,114 resolutions**. Cause: the widened row carries `name None`, and the consumer at :32412
skips it ("a table route names no term"). The change was REVERTED (`git checkout -- tether.py`);
HEAD is `4ad43b08` and nothing unverified was committed. The figure gives the shape: Fig 1 "one bet
per object slot, every action" -- the bet exists per slot; the press carries no slot back to it.

WHAT A REAL FIX REQUIRES (design, not yet built): the selection has to return WHICH TERM it acted
through, not only an action and coordinate -- e.g. `_took` taking the slot/term that won the press,
so `_fed_rows` can name it and a resolution can settle or refute it. That touches `choose`'s
contract across every exit (witnesses, ground, learning, frontier, draw), which is why a one-line
widening could not do it. It needs its own pre-registration, a must-fail test per exit, and the
same probe as its refuter (`fed` non-empty, then settled/refuted counts move).

NO CAPABILITY CLAIM: this is a measured wiring gap, not a score. The public scalar is untouched,
no submission was made, and the 2-pending cap is not involved.
