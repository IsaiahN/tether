# The Tether figures, in plain words

Companion to the technical text. The technical version stays as it is:
`docs/01-FOUNDATIONS/03-FIGURES_TEXT.md`, regenerated from the SVGs by
`conform/figtext.py`, plus the pre-V4 archive
`FIGURES_TEXT_ARCHIVE_pre-V4.md` in this folder. This file is the
human-readable layer under that technical text. It adds no new rules.
Where this file and the technical text or the code disagree, the
technical text and the code win. What this file does add is the
concepts from the nine blog posts (Substack adventuresinml, mirrored
on Medium) that the figure text understates, marked **Underscored**
where a post carries a concept the figures only touch lightly.

Reading order for a first pass: Fig 1, Fig 2, Fig 5, Fig 6, Fig 12,
Fig 13. Everything else is depth behind those.

Caption promotions from the posts (2026-12-30, in the V4 slides and
the technical text): Fig 1 seed-in-room (Last Mile), Fig 2 informed
baseline, and collapse scoped to person, body of work, or agents
alike (Last Mile, How Intelligence), Fig 3
missing middle (Last Mile, Tacit Knowledge), Fig 5 compression is
not neutral (Scanning Books), Fig 6 inverse problem (How
Intelligence), Fig 8 a frame cannot certify itself (Arrival),
Fig 9 better question reaches further (Library of Babel), Fig 10
attention is not a verdict (RSI Trap, Society of Agents), Fig 12
observational equivalence (How Intelligence), Fig 13 every
measurement assumes these six (Hard Problem). Concepts that stayed
in this file only are listed per figure under From the posts.

## The self-consistency map

The fourteen figures are one rule set stated from fourteen sides.
These joins are where a reading must agree with itself, and where
most misreadings break:

- **Admission is one rule in three places.** Fig 1 (keep per-slot
  error, admit only what pays), Fig 5 (guards are a product: support,
  reachability, novelty; any zero kills it), and Fig 12 (the price of
  an arrangement is logarithmic in the bonds available) must give the
  same answer for the same candidate term.
- **The ground is one object in three places.** Fig 2 (an anchor
  neither side can persuade), Fig 10 (a keeper who may set up the
  test but never decide it), and Fig 11 (a maintained habitat where
  seats introduce and the ground decides) describe the same refusal
  from the checker side, the keeper side, and the place side.
- **Closure moves only by import.** Fig 6 (mixing old atoms makes no
  new atom), Fig 8 (recombining a closure adds nothing; failed search
  proves no absence), and Fig 9 (ask whether the answer is already
  inside before searching outside) are one claim at three moments.
- **Scales connect by filter, not by copy.** Fig 4 (the membrane
  sends shortcuts down, never a recording of one success) and Fig 7
  (progress is measured per handoff between rooms) must agree on
  what crosses a scale boundary: a compressed, named result, with
  its loss attached.
- **Sameness is always relative to an instrument.** Fig 12 (two
  names, one referent only under a stated test) and Fig 14 (every
  reading shows some things and hides others) govern each other:
  never say two things are the same without saying what was measured.

## Fig 1: The Agent

Plain: the agent keeps a separate error count for each tracked thing,
never one blended average, so one bad thing cannot hide inside a
good average. A new part joins only if it is useful, reachable, new,
and makes the whole description shorter. The shape of the answer
being looked for is itself a term in the library, not a preference
taped to the side.

Technical: r_i per slot s, unaggregated; ROUTE sorts
transferred/novel/broken/refuted; admission iff support ×
reachability × novelty, and |f| + left(R,f) below |R|.

From the posts: **Underscored** from *The Last Mile of Intelligence*:
a seed does not carry its result inside it; it grows in the room it
lands in, so the same agent in a different room is a different
learner. **Underscored** from *They're Scanning Books*: a new term
earns admission only under consequence, when contact with the world
pays or refuses it, not because it compresses the training shelf
neatly. Internal scores (coverage, compression, attention) are not
evidence, a point the *Recursive Self-Improvement Trap* makes about
prestige never counting as action budget. **Underscored**: the
dated, append-only record is the evidence (provenance: what was
tried, in what order, and what the outside check said). Content
can be generated instantly, even by generative tools; elapsed
time and witnessed order cannot be manufactured after the fact,
which is what lets a paper trail tell real work from fabricated
work.

## Fig 2: The Ground

Plain: two checkers who only ever check each other can drift
together and both be wrong in the same direction. The actors in the
panels are deliberately mixed kinds, a person, a computer, and a
book, because a frame can be any of them: a person reasoning in a
circle or with a chatbot that only agrees back, a group, agents
training on their own output, or a body of work that is one recorded
point of view (usually opinion mixed with anecdote and some data)
citing only itself. This loop, lived at human speed, is the
mechanism behind groupthink and hype cascades as well as the
automated case. Agreement counts
only when the errors are independent given the truth, or when both
are measured against something fixed that neither can talk round.
A market does not count as that fixed thing, because a market moves
when its participants push it.

Technical: anchor Y exogenous and frame-invariant; errors
independent given the parameter; a shared source collapses the
effective sample size toward one; instruments must discriminate
between rival sources and beat the baseline the room already has.

From the posts: **Underscored** from *How Intelligence Actually
Works*: the same output can come from different sources (the green
that RGB mixing and CMYK printing both produce), so a test that
cannot tell rival sources apart has measured nothing, however often
it agrees with itself. **Underscored** from *The Last Mile*: beating
the room's informed baseline, what a good player at that table
already knows, is the minimum bar for calling agreement evidence.
In established vocabulary: an anchor is exogenous ground truth, an
oracle not subject to Goodharting, and drifting together without one
is collapse inside an echo chamber. Collapse is this loop
regardless of who or what is in the loop: people, agents/models,
or books/documents. The scope is any frame, not only models: a single person reasoning in a circle, a body of work
citing only itself, or agents training on their own output all
collapse the same way, the last being the automated case the posts
call model collapse.

## Fig 3: The Dependency Chain

Plain: work on a chain only counts where every earlier step actually
receives its input. The numbers are the order, and each step states
its value concretely: perception is real contact with what is
there, vocabulary gives parts names so differences can be worked
on, the objective makes progress checkable, planning picks a
route instead of wandering, and learning carries verified wins to
the next problem. Fix the first missing step before polishing the
later ones, because nothing above a break can rescue the break, and
a step that never receives its input cannot be tested at all. Say
plainly where the chain stops: measured, or assumed.

Technical: if link k is unreached, inputs to later links are
undefined; only the link feeding the break is testable; where the
break sits depends on the reading, not on the chain itself.

From the posts: **Underscored** from *Decoding Tacit Knowledge* and
*The Last Mile*: the middle links are where the vocabulary is
missing (affordances, in Gibson's word; core knowledge, in
Spelke's), so failures persist undetected in the middle of the chain
while the ends look fine. That is the binder's blind spot in figure
terms: the tape records the ends of the chain and not the middle.

## Fig 4: The Membrane

Plain: when a small group succeeds and a larger one takes over, what
crosses the boundary downward is a shortcut with a name, not a
recording of the one success. The same loop and the same naming rule
run at every size; only the cast changes.

Technical: a size-invariant kernel (the loop and the naming rule);
the membrane is a directed filter, abstraction going up and
concretisation coming back down.

From the posts: *How a Society of Agents* is this figure at group
scale, and *Decoding Tacit Knowledge* supplies the return trip: a
correction sent back down a scale arrives as subtext, in the
receiving scale's own terms, or it does not arrive at all.

## Fig 5: The Mint Pipeline

Plain: a new idea is admitted only if it explains a lot for how
short it is, where explanatory power and brevity are both measured
and the guards multiply: a useful but unreachable idea, and a
reachable but already-known idea, both contribute exactly nothing.

Technical: guards are multiplicative across search stages (support
before search, reachability during, novelty after); the description
length bargain decides admission.

From the posts: **Underscored** from *They're Scanning Books*:
compression is not neutral, because the code that states a term
charges for its atoms and for the bonds between them, so two
compressions of the same data can be different terms. From
*Decoding Tacit Knowledge*: ultra-compression, a few words carrying
a whole idea, is a bond doing its job, and its cost is exactly the
arrangement information those few words record.

## Fig 6: Closure and Reachability

Plain: you cannot make a genuinely new building block by mixing the
ones you have, at any depth. A new block arrives only by import,
with its papers: where it came from, when, and who witnessed it.
That paper trail is what tells a real import from a fabricated one:
generative tools can manufacture content instantly, but elapsed
time and a witnessed, ordered history cannot be manufactured after
the fact. Reachability falls when a refusal removes standing, and
search inside the closure can estimate the reach but never extend
it.

Technical: minting composes within closure(Γ) and adds no atom;
import, through a provenance gate and a shadow test, alone expands
atoms and reach.

From the posts: *The Library of Babel* is the inside of this figure:
a closed library can be searched forever without gaining a book.
**Underscored** from *How Intelligence Actually Works*: the
exception that proves the rule is a true generator, something that
produces terms not derivable from the shelf; absent that, only
import moves the wall. In established vocabulary the inside of the
closure is an inverse problem: many sources map to one output, and
no amount of recombination recovers which source it was.

## Fig 7: The Room Chain

Headline: how you make progress from decision to decision, reducing
the residual (the unknowns still carried) at each handoff.

Plain: if every new room is just the last room again, the chain is
going in circles. Rooms are refreshed before they go stale and
kept matched to the question being asked: independence decays
with use, so a checking room calibrated against too long must be
rotated for a fresh one, and a room whose sameness is fixed at
origin can only be replaced. When the correlation is near one, the room is
spent in the collapse sense: negotiation between near-identical
frames, differences averaged out to nothing like a flat gradient.
The remedy is variety, fresh perspectives, data and frames for
clarity, kept balanced so redundant views cannot stack the vote:
two against one, or many against few, can feel persuasive on
their own, but only the ground actually decides. A room also
becomes less trustworthy and less useful the longer its parties
work together and build shared points of view: their differences
are what keep them honest, but because updating runs both ways,
time together erodes exactly those differences. There is no final room: a room satisfies
the core search goal when the answer is in closure, while the
library as a whole is never complete. Truth here is the full
reality no single view pictures; each room is a partial slice,
and even the collective slices miss kinds of data about the
same experience. The grounded chain is the checked one: every
room verifies against the ground and leaves a dated receipt,
a provenance chain in the timeline that cannot be rewritten;
the mirror chain, by contrast, is stale from the start. Agreement inside one room is variation, not a
verdict; the verdict happens between rooms, where selection happens,
and progress is scored per handoff.

Technical: external selection between rooms is where ground votes;
the handoff quantity combines room diversity with selection
pressure.

From the posts: **Underscored** from *How a Society of Agents*: one
agent over time is a group too, its earlier rooms checking its later
ones, which is why the same agent can drift or correct depending on
whether its own past rooms still hold independent records. Group
magnification is not automatic; it is the product of genuinely
different rooms and a real selection between them.

## Fig 8: The Union Surplus

Plain: two frames with the same sources add nothing by meeting.
Recombining what a closure already contains can never certify the
closure itself, and failing to find something inside it proves
nothing about whether it is there.

Technical: closure composition is idempotent; self-certification is
bounded (Gödel 1931, Tarski 1936, Chaitin 1974); a failed search is
not a proof of absence.

From the posts: **Underscored**, now stated plainly on Fig 8 itself
(a promotion from the *Arrival* framing): a frame cannot certify
itself from inside its own books.
*Arrival of the Fittest* gives the worked cases behind this figure
(retrodictions where independent lines converged, such as the
elliptic-curve work behind Fermat's Last Theorem); *How
Intelligence* states the asymmetry in plain form: a trace that
exists can in principle be found by a better instrument, while a
trace that does not exist can never be closed from inside.

## Fig 9: Leave, Arrive, Search

Plain: before searching anywhere, check whether the answer is
already in the room. If not, look up what frame might hold it, matching on
shape: how many parts it takes, whether order matters, and at what
scale it lives.

Technical: a verdict step (a witness is required for "already
inside"), then lookup by arity, symmetry and scale, matching effects
in one pass.

From the posts: **Underscored** from *The Library of Babel*: the
searcher is part of the equipment. Steering the direction of search
means stating the sought shape in effect terms precise enough that
proximity in the library means proximity in effect, which is what
lets a lookup find a holder instead of a lookalike. A better
question raises reach before any search begins.

## Fig 10: The Ground Maintainer

Plain: the keeper of the shared test may lay out the labels, the
instruments and the records, and must keep the test honest, but
must never decide who is right. The ground itself does not decay;
the channel to it does, and maintaining the channel is the job.

Technical: offices are typed positions with exact absences; seam
work makes defects statable without grounding them; the ground is
invariant and the channel decays.

From the posts: **Underscored** from *How a Society of Agents*: the
shared store needs a named maintainer, and a member that stalls or
crashes is a channel failure, handled by routing around the channel,
never by lowering the test. The maintainer is the outside source
that keeps the anchor working for the frames in Fig 2, and the
anonymity runs both ways: the frames cannot identify or reach the
maintainer, and the maintainer sees no names or prestige, so
reputation cannot cloud judgement and the anchor stays
unpersuadable. Prestige is not action; mistaking one for the other
corrupts many systems and is a persistent problem in social
systems. The balance: the maintainer(s) are in a different room, with a
different problem and the same weaknesses as the frames (drift,
prestige capture, stale calibration), so objectivity and
distance are needed on that side too, and refresh applies there
as well. The seat map adds two duties the panels presuppose: the
maintainer never looks inside the frames (its blindness to the
interiors is the zero-knowledge condition that keeps its rulings
independent), and it decides what evidence gets collected at all,
by lot or open rules, with rulings written down so mistakes can
be found later. The same fit rule governs staying in a role: whoever can
best answer the room's current question fills it, and cedes or
shifts when the room's nature changes, even if they were the
right presence several rooms back. **Underscored** from *The Last Mile*:
keeping the test fair means designing it so the room's own informed
baseline is beaten honestly, with stakes declared in advance. The
*Recursive Self-Improvement Trap* states the same office from the
other side: prestige (attention, reputation) is a separate currency
from action budget, the keeper may count the first, and neither may
be spent as the second.

## Fig 11: The Habitat

Plain: what an agent or system can do depends on the place it lands, not only
on the agent itself. Capability is a property of agent and habitat
together. Isolation is never removal of the habitat; it is
substitution of one habitat for another, deliberate and named.

Technical: three modes (unmaintained, maintained, isolated); seats
introduce, the ground decides; the habitat is enumerated, never
composed.

From the posts: *How a Society of Agents* (the room as habitat) and
*The Last Mile* (the seed grown by its room) are this figure worked
end to end. **Underscored** from the *Recursive Self-Improvement
Trap*: substrate claims ("runs anywhere") are habitat claims in
disguise, and the figure grades them by naming the habitat, not by
trusting the label.

## Fig 12: The Bond

Plain: the same parts in a different arrangement can be a different
thing, and the arrangement is information the ingredient list does
not contain. Seven bonds join two operands; negation joins nothing
and refuses a claim. Whether swapping the parts changes the meaning
(symmetrical bonds) decides whether an arrangement is a new term or
a new spelling of an old one.

Technical: a bond is a typed binary relation; symmetric bonds
collapse k! spellings to one term; the price formula in the
Operators table charges log₂(k!) against the sequence code.

From the posts: **Underscored** from *How Intelligence Actually
Works*, whose three worked examples are this figure in plain dress:
the same green from RGB and from CMYK (two paths, one output under
one instrument), a video frame against a photograph (a frozen slice
against a living arrangement), and lab-grown against mined diamonds
(identical to every ordinary test, separable by isotope trace). In
established vocabulary: what cannot be told apart under one
instrument is observational equivalence under that instrument, and
identity claimed without naming the instrument is the error this
figure exists to refuse. **Underscored** from *Decoding Tacit
Knowledge*: a bond name carried in a few words is ultra-compression
of the arrangement test itself.

## Fig 13: The Minimum Viable Set

Plain: six basic ingredients, in two teams of three, and the teams
only work paired across the boundary: states (space, time, energy)
cross structures (spectrum, gradient, network). Remove any one and
some established law loses its derivation; that removal test is the
claim's falsifier.

Technical: states cross structures only; each member indivisible
and load-bearing; composition alternates kinds, never within one.

From the posts: **Underscored** from *The Hard Problem Is About
Source*: measurement already presupposes the six. Any measurement
is of something, somewhere, sometime, with some energy, ordered so
more and less can be said, differing from a neighbour by a directed
difference, among things that relate. The hard problem, in figure
terms, is about the source the measuring frame cannot see (Fig 14),
not about the readings it can. The removal test is open to any
field that can run it; that invitation is standing.

## Fig 14: The Readings and Projections (provisional)

Plain: every way of looking shows some things clearly and hides the
rest. A reading is a use of the figures, not a seventh member of
them, and what one reading discards re-enters another as noise: the
rain that one instrument throws away is another instrument's signal.

Technical: readings are uses, not members; each instrument is
complete for one class of questions and blind to others; discards
re-enter as noise in neighbouring readings.

From the posts: the nine posts are themselves readings of this set,
each complete for its question and blind to the others' (the Friday
table, the game library, the society of agents). **Underscored**
from *How Intelligence Actually Works*: two sources that agree under
every instrument currently available are indistinguishable, not
identical, and the figure's discipline is to keep that sentence
falsifiable by naming the instrument that would separate them.

## The Operators and Symbols tables, in plain words

Operators: nine rows, eight bonds plus negation. The yes/no pill
says whether swapping the operands changes the meaning. The split
that matters most is the old or-glyph, now two bonds: disjunction
(∥₁, either suffices) and parallel composition (∥₂, side by side,
neither waiting). **Underscored**: the corpus of work that uses
these glyphs refused, by its own usage, to let the second sense
travel under the first's name; the table records that refusal rather
than smoothing it over.

Symbols: read the symbol column first, then the name column, then
the definition. The six substrate words (space, time, energy,
spectrum, gradient, network) are the Fig 13 set; the ground is the
anchor (the name Fig 2 uses); the habitat is the field of contact
(Fig 11). **Underscored**: a symbol is a claim about what can be
stated, so an unfamiliar symbol in a formula is a missing definition
in the reading, not a defect in the formula; supply the definition
from this table before arguing with the formula.

## Where the posts carry more than the figures

Deliberately not promoted into figure text, because they are
exemplars and instantiations rather than rules: the Friday game
table (*The Last Mile*), the diamond and colour examples (*How
Intelligence*), the CPU-only agent build (*Recursive Self-Improvement
Trap*), and the society's staffing rules (*How a Society of Agents*).
Each is cited above at the figure it illustrates. If an exemplar
starts deciding cases the figures cannot, that is the signal to
promote it here first, and into the SVGs only after it survives the
coverage audit in `FIGURE_V4_COVERAGE.md`.
