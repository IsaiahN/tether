WATSON 145 — the kernel-checked development bears on RDL's CONSTRAINT, not its THRESHOLD

USER, 2026-11-30: "'it cannot tell us whether RDL's release gate is right' why not do a watson
tether loop to see if theres substantive evidence" — a fair challenge; the first claim was made
from a README, not from the closure. The loop was run over `tether-lean` (cloned, Lean 4.36.0).

QUESTION (effect terms): does the kernel-checked development contain substantive evidence bearing
on RDL's C4 release gate?

DOMAIN CENSUS: (a) the release THRESHOLD (tier k released when settled at k-1 >= MIN_SETTLED) —
actors: the policy constant / the search order; currency: what it may change; anchor: Fig 10, a
declared convention. (b) the CONSTRAINT on what released material may become — actors: preload /
membrane / admission; currency: standing; anchor: Fig 4 and Fig 12. Order: constraint first.

TETHER (primary, read at the write site in `LeanReceipts/`, verbatim):
  - RoundTrip.lean:335-336 `theorem headStart_descends : crossDown Cargo.headStart = some
    Cargo.headStart := rfl`
  - RoundTrip.lean:360-361 `theorem crossDown_iff_headStart (c : Cargo) :
    crossDown c ≠ none ↔ c = Cargo.headStart`
    -> DOWNWARD crossing is EXACTLY head starts and nothing else. Fig 4 :24, quoted there:
    "downward: something that makes the next search cheaper. Never a replay of what worked once."
  - DB2Remainders.lean:231 `def admitOK (M : MintModel) (cur : Currencies) (e : Entry) : Prop :=
    mintOK M cur e.term ∧ e.origin ≠ Origin.refused`
  - DB2Remainders.lean:251 `theorem admission_guards_all_present` : Support / Reachable / Novel /
    bargainAt at zero each imply NOT admitOK.
  - DB2Remainders.lean:332 `theorem nothing_composes_over_unadmitted`.
  Verdict: TRIANGULATED (Fig 4 + Fig 12 + Fig 5, formalized).

WORLD (secondary): ontology-alignment practice (Laparra et al., LREC 2012, read earlier) maps an
existing resource into an existing ontology rather than adding primitives. Corroborates; does not
decide.

VERDICT:
  - ON THE CONSTRAINT: SUBSTANTIVE EVIDENCE, kernel-checked. The development proves a head start
    can only descend and that admission to composition needs the three guards and the bargain,
    untouched. So the tempting "fix RDL" route -- giving released preloads standing, or letting
    them bypass admission -- would contradict `crossDown_iff_headStart` and `admitOK`. That is not
    a matter of taste; it is a theorem.
  - ON THE THRESHOLD: NO EVIDENCE. Grepping the whole development for tier / MIN_SETTLED / release
    finds only the head-start lines; no theorem mentions the release schedule. MIN_SETTLED is a
    DECLARED CONVENTION (Fig 10), which the seat authors and the reviewer moves, and which the Lean
    development deliberately does not decide.
  - So the earlier sentence was half right and half under-claimed: correct for the threshold,
    wrong to imply the development has nothing to say about RDL. It decides what the release gate
    may NEVER become, and leaves only its constant open.

Correction recorded rather than the earlier claim silently dropped. Build of the development is
running in the background; this loop read the SOURCE and does not depend on it.
