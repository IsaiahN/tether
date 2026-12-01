WATSON 141 — re-opening WATSON 62: feasibility check before any build

USER, 2026-11-30: "re-open WATSON 62 for the full translator." This AUTHORIZES reversing the
standing "do NOT build corpus_bridge.py" ruling (`352bd614`, WATSON 62 :103). No code has been
changed by this record.

RE-DERIVATION (why this object is not the refused one): WATSON 62 refused a bridge that would
"compile preload bonds into Terms" — handing a prior standing, breaking C3 and the wipe-Γ ablation
(Fig 2: a checker cannot produce what it checks). The authorized object is a TRANSLATOR that emits
candidates with NO standing, judged by the existing bargain/ground. So the ruling can be re-opened
without breaking its reason — provided the translator never writes standing and never installs a
term into Γ.

FEASIBILITY CENSUS (run this session, not assumed): tier-4 card text (13 cards) against the
agent's DECLARED grammar vocabulary —
  grammar.PRIMES   (13): BE_AT TOUCH BECOME BECAUSE SAME OTHER NOT EXIST CAN ALL SOME ONE NONE
  grammar.HEADS     (9): SEE CHANGED SETTLE STAND WANT GROUND DERIVE PAY NEED
  grammar.TERMINALS (3): PERCEIVE BET ACT
  grammar.json operators (8): + ∥ ≡ → ⇒ − ⋛ ¬ ; frames: DO HAPPEN MOVE BE WHERE WHEN TOUCH INSIDE
  grammar.json frames_nsm connectives (9): AND NOT IF BECAUSE THE SAME MORE LIKE MAYBE CAN
Using `rdl_parse._words` on the first four cards, the tokens NOT in any of those sets are:
  "A state asks for its structure" — 12/12 unknown: ask, gradient, network, only, q, residual,
    spectrum, state, that, the, those, touch
  "A structure asks for its states" — 12/12 unknown: ask, energy, only, q, residual, space,
    structure, that, the, those, time, touch
  "Across the kinds only IF..." — 11/11 unknown: accept, ask, between, bond, if, kind, missing,
    state, structure, the, them
  "Could it be re..." — 27/27 unknown: answer, ask, budget, by, closure, contact, effect, habitat,
    if, its, missing, more, ...
Some of these DO exist elsewhere: `grammar.json['substrate']` names space, time, energy, spectrum,
gradient, network, rule, and `library/build_library.py:348-440` stamps substrate onto library
entries from readings. But there is NO DECLARED MAPPING from card tokens to those substrate names,
nor to atoms, for ask / state / structure / residual / bond / IF...THEN / accept / missing.

CONSEQUENCE: a translator built today from the declared vocabulary would emit ZERO fully
translated cards. That is a half-mechanism and is NOT shipped. The blocker is not the ruling (now
re-opened) and not the parser — `rdl_parse.card_bonds` already splits the operator structure — it
is a VOCABULARY ENTRY question: which existing atom/substrate/entry does each card token mean?

THE RULE IT HITS: the project's entry rule (§11 / LIB §12.0) admits an atom only when the loop
cannot run without it or the agent minted a crude version first, stamped `ADMITTED` at entry.
Admitting `ask`, `state`, `structure`, `residual`, `bond` as new primes would be the species change
WATSON 54/M2 forbids doing silently, and would also change the ablation's subject. Fig 9 :60: a
filter never hands a verdict; a mapping invented by the seat would be a meaning supplied to the
agent, which the proctor rules forbid ("supply the MEANS, never the MEANING").

WHAT IS NEEDED BEFORE CODE (three options, a decision, not a design choice):
  1. A DECLARED TOKEN MAP — for each card token, name the existing library entry/substrate/atom it
     denotes, with a source, so the translator is a lookup with provenance rather than an invented
     semantics. Then build.
  2. An ENTRY RULING admitting the needed NSM primes as atoms, stamped `ADMITTED` under the clause,
     accepting that the ablation's subject changes.
  3. HOLD — keep stages 1/2 and record that the translator is vocabulary-blocked.

FIGURE CENSUS: Fig 1 per-slot A · Fig 2 checker cannot judge itself A (bearing) · Fig 4 methods
across membrane A · Fig 5 mint-if-pays A · Fig 9 filters-not-verdicts A (bearing) · Fig 11 contact /
substituted habitat A · Fig 13 standing from ground A. Strained: none.

No code changed. The v10/v11 ground record and the finalist rule are untouched.
