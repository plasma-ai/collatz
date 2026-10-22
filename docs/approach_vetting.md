---
name: approach_vetting
desc: |
  Develop consequential proof routes with editable arguments, shared
  provisional work, and targeted checks. Scope countermodels and cost
  bounds to their actual hypotheses; use the corpus and literature
  without treating existing decompositions as the research boundary.
tags: []
sources: []
created: 2026-07-24T15:00:00Z
updated: 2026-10-19T02:42:21Z
---

# approach_vetting

***

Research should try to resolve consequential mathematical problems. Construct
objects, attempt proofs, seek useful estimates, and revise the argument when the
mathematics demands it. The corpus supplies prior knowledge, including valuable
counterexamples; its named routes and reductions are neither privileged nor
exhaustive. A new approach need not pass through the existing local claims or
use one preferred set of mathematical objects.

The checks below help choose and improve an attack. Use a check when its outcome
could change the next mathematical move. They are not an admission procedure,
and passing them does not establish a theorem. A promising construction may need
sustained development before its strongest formulation becomes clear.

## Develop the argument

Establish the exact target: domain, quantifiers, hypotheses, conventions, and
what would constitute a proof or disproof. Resolve routine ambiguity from
context and reliable sources. If an ambiguity would change the assigned
objective, expose it while continuing useful work that does not depend on the
answer.

Every sustained attack keeps an editable [[anatomy|proof sketch]]: the target,
proposed implications, established inputs at their actual scope, provisional
assumptions, and consequential gaps. The researcher may replace the intermediate
statements, decomposition, or whole route. Initial scouting can precede a
sketch, and a sketch may have several major gaps. Update it when the argument
changes, rather than turning every calculation into a filing task.

Move between concrete examples and general arguments. Explore analogies,
unfamiliar theories, counterexamples, and new representations; seek invariants,
extremal cases, and transformations that make a route possible. Pursue distinct
strategies when they offer different ways around an obstruction. Scouting and
new ideas need no Lean encoding before investigation.

Ask what makes the difficult step more tractable. A construction may expose a
new invariant; an estimate may remove a hypothesis or supply missing uniformity;
a counterexample may redirect a serious attack. An auxiliary lemma matters
through what it enables. Counts of claim cards, verified statements, computed
cases, or closed boxes do not measure progress toward the target. Continue while
useful work remains within the actual assignment and resources. A failed idea, a
preliminary result, or the fact that the target is open does not end the
attempt. When the mechanism fails, locate where it broke and write a post-mortem
that asks from first principles whether to retry the same angle or a slightly
different one, or to revise the sketch and try a wholly different angle
([[research]] "Develop the argument"); a retry carries what the post-mortem
taught, rather than polishing the same stalled argument. At an assignment
boundary, preserve the unresolved gap and best next attempt. There is no quota
of successful lemmas per interval.

Integrate inexpensive checks into discovery where they can change the next move.
Try to falsify pivotal conjectures; test boundary cases, quantifier order, and
parameter dependence. Inspect uniformity, signs, strict descent, correlated
quantities, and exchanges of limits or sums where the argument uses them. A
short calculation can settle an uncertainty without another assignment. These
author checks improve the argument but do not establish independent standing.

Work may be shared and developed provisionally across researchers. State the
working assumptions clearly in the shared argument so dependent conclusions
retain their qualifications without repetitive disclaimers. Reuse, composition,
and a candidate gap closure do not automatically commission independent review.
Commission that review only when a pivotal uncertainty in a credible route
threatens substantial wasted effort and resolving it is plainly worthwhile.
Until then, conditional work can test whether the route deserves a larger
investment. Self-review and repeated use do not raise a tier; the full contract
is [[verification|independent verification]].

Look for useful compositions of existing results as well as new constructions.
Check the interfaces: object convention, domain, quantifiers, hypotheses, and
current standing. Joining two results can be decisive, but a stronger tier or
another repackaging does not itself advance their shared unresolved target.

## Compare substance, not vocabulary

To assess a reformulation, state what object it constructs or computes, which
implication it proposes, and where the old difficulty remains. An equivalent
formulation can be valuable if it brings an effective tool into reach. Giving
the hardest assumption a new name leaves that assumption open. Compare with
relevant open and refuted approaches, including their hypotheses, before
claiming novelty or interpreting an old obstruction as applicable.

The outside literature is also prior knowledge. Read relevant primary sources
when choosing a sustained attack or claiming an advance over published work;
compare exact hypotheses and conclusions. Search effort should answer the
mathematical question at hand. Neither an internal check nor a literature search
certifies novelty by itself, and an incomplete search should be described as
such. New work need not fit a category already present in the library.

A sufficient condition K for a target Q earns interest through the implication K
-> Q and a plausible way to attack K. Give the implication's actual proof or
open bridge; do not require a kernel certificate before investigating it. If Q
-> K also holds, K is equivalent to the target: explain which new operation or
theorem its formulation enables. A proposed strict weakening K' needs both K ->
K' and K' -> Q, with strictness justified separately; it cannot strictly weaken
an equivalent K while remaining sufficient in the same mathematical setting. One
may instead replace the route or attack a different sufficient condition.

## Apply an obstruction at its actual scope

A countermodel defeats an implication only when it satisfies that implication's
hypotheses and falsifies its conclusion. Identify both. An analogy, a family
name, or a shared observable is insufficient. A failed implication can leave
useful ingredients, a narrower theorem, or a different argument using the same
objects. Preserve the witness and the precise failure; do not turn it into a ban
on a whole research direction. The general almost-all/all gap is equally
specific: a density-one conclusion leaves the exceptional starts unresolved
until another argument handles them.

Read the carrying statement and its standing before using an obstruction. A
conditional bound remains conditional, and an author's candidate proof does not
acquire independent standing by appearing in this guide. Revisiting a rejected
route should explain the changed hypothesis, added information, construction, or
correction that matters. Revisiting the mathematics wiki's own obstruction is
welcome when there is a mathematical reason to doubt or sharpen it. A new
identity may be developed and used provisionally with its status visible; it
need not already have a carrying claim ID.

A theorem holding outside a null or dimension-zero exceptional set does not
alone exclude a specified countable family: that family may lie entirely in the
exceptions. Useful additions could classify the exceptions, prove disjointness
from the target family, or establish stronger uniform control. Match hypotheses
just as carefully: algebraicity or positive entropy cannot be silently assumed
when applying a theorem. A legitimate consequence of a hypothesized
counterexample may be used in a contradiction proof; deriving it only from the
desired conclusion would be circular.

Cost bounds constrain a mechanism under a specified resource and certificate
model. They can favor another construction or a better reduction without
constituting mathematical impossibility. Compare the actual remaining work with
the strongest relevant alternative, rather than expanding a census merely
because more cases can be computed.

## Use computations to decide something

State what an experiment can distinguish and what it cannot prove. Before a
large run, check its setup on small cases and consider whether a simpler test
answers the research question. Use exact arithmetic or certified bounds where
the conclusion requires them; justify numerical precision when it affects the
inference. Exploratory numerics may suggest a route without certifying it.

An inexpensive exact-arithmetic case can expose a false foothold before a large
construction depends on it. Choose cases that distinguish the proposed
mechanisms, include relevant boundary conditions, and vary the invariant that
controls the outcome. A finite passing sample leaves universal and eventual
claims open. A counterexample should retain enough input and code to reproduce
the failure. Constructing the witness is different from naming the condition a
witness would satisfy.

Overlapping constructions or repeated observations may share the same underlying
information. Account for their dependence before interpreting sample counts as
statistical evidence; explain the effective sample. When testing a prediction,
state it before observing the result. Exploratory computations may discover an
unexpected pattern; label that discovery honestly instead of presenting it as a
prior prediction.

Checks must test the content they claim to test and fail through a nonzero exit.
Read the actual formula, input domain, and checked predicate; a constant
comparison detached from them does not validate the claimed guard. A targeted
negative control or mutation in scratch can expose a detached guard, a shifted
witness, or a corrupted generated table. Use these where they test a plausible
failure; there is no requirement to mutate every check after every repair.
Preserve the data and mathematical coverage needed to reproduce the conclusion
under [[anatomy|the evidence contract]].

## Record the useful mathematics faithfully

Retain the idea, what it could establish, its mathematical support, and the gap
or obstruction that matters. Research notes have no prescribed headings or
filing ladder. Precise claims belong in theory under [[anatomy]], but every
exploratory observation need not become a claim card. Useful partial results,
exact witnesses, and justified corrections belong in the corpus; temporary
assignments, progress reports, and execution logs do not.

Preserve qualifiers when citing a statement. Distinguish sufficient from
necessary thresholds, finite coverage from universal claims, and a source
theorem from a proposed application. Read the exact derivation and the consumed
hypotheses before strengthening a conclusion. Do not characterize an independent
verdict more strongly than the retained record allows, or present unfinished
repairs as acceptance. Ordinary corrections and provisional continuation can
proceed while the limitations remain explicit; any claimed tier still needs its
full warrant.

## Collatz-specific

The rules below are specific to this repository and hold in addition to the
shared text above; a sentence that differs from the shared text says that it
governs here.

The target Q of the shared text is Collatz. Orbit-free formulations are one
option, not a requirement. Orbit ensembles can reuse the same event after
trajectories merge: deduplicate those events or account for their dependence
before using sample counts for statistical significance. A literal comparison
such as `145 > 114` cannot establish that a derived guard requires r >= 146. A
sufficient threshold is not a necessary one: L574's uniform sufficient staircase
P_2 = 150 does not replace its exact necessary threshold s_2 >= 139.

### Transfer identities and affine comparisons

The interaction between archimedean size and 2-adic or 3-adic information is a
useful organizing lens for several existing routes. It is not a classification
of every possible Collatz proof. For an attack using it, write the actual
transfer identity and the quantities it controls. Useful existing examples are
L371's cell threshold T and floor F, with T - F = 2^K/Delta and its classified
inhabited exceptions; L369's floor-adic congruence on the corner slice; and
L568's zero-run and coset dictionary. Read L568's conditional inventory and
transfer obligations before treating full-period identities as bounds on actual
anchored orbit windows.

Affine comparisons help locate information a proposed argument discards:

- **Twin transport.** If the complete argument transports to the shortcut 3n - 1
  map, test its conclusion on that map's cycles, including {1}, {5, 7, 10}, and
  the 17-cycle. A contradiction refutes that transported cycle-exclusion or
  all-orbits-home argument. Those cycles do not refute a divergence-only
  theorem. A sign-independent intermediate result may still be useful in an
  argument that later uses additional arithmetic.
- **Candidate scaling.** In a fixed cycle cell (r, E), the affine candidate
  satisfies x_c(w) = c x_1(w), with denominator 2^E - 3^r. The recorded
  saturation fixture uses c = 2^E - 3^r to realize the cell's words. An
  exclusion comparison made solely from covariant quantities cannot distinguish
  that inhabited case if its hypotheses, domain, and conclusion also transport.
  Check integrality filters and the deciding inequality explicitly; scaling a
  rational candidate need not preserve the relevant integer domain.
- **Conjugation.** In the coordinate u = x + c/3, the Syracuse branch matrix is
  [3/2^a, c/3; 0, 1]. Conjugating by diag(1/c, 1), for nonzero c, gives the c =
  1 family. A quantity invariant under this conjugation supplies no distinction
  by itself. The argument may still use a lattice, positivity condition, or
  admissible itinerary that the conjugation does not preserve; inspect those
  inputs before drawing a rejection verdict.
- **Negation isometry.** The offset measures in the recorded Hochman bridge have
  the same distances and exact overlaps at c = +1 and c = -1, hence the same
  entropy and dimension data. This obstructs that proposed sign distinction
  through the unconditioned measure. It does not cover a different measure or a
  theorem with additional arithmetic hypotheses. Equality on a small numerical
  window is a useful clue, not a proof of transport at every scale.

The
[recorded corner fixtures](../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/recorded_ideation_kills_corner/_index.md)
retain those proposals, their arguments, and their stated standing. The
homogeneous c = 0 family can also diagnose an observable that discards carry
replenishment. Likewise, an O(1) additive term in a growing orbit may disappear
from a chosen asymptotic statistic. Neither observation alone proves that the
discarded information is irrelevant to every possible argument; accumulation and
uniform error bounds can matter.

For a claimed sign observable, inspect the formula, comparison domain, and input
actually consumed. Negation transport over a symmetric domain may explain an
apparent difference between positive samples. L16 gives the level-system
transport, while L146 defines sign consumption and distinguishes truth-value
separation from attribution to oriented inputs; L147 supplies witnesses. In
particular, symmetry alone is not a universal classifier: c\*sign(x) is
invariant under simultaneous negation and still reads oriented data. There is no
mandatory sign taxonomy to complete before computing.

### Countermodels for statistical and storage arguments

L34 adjoins an abstract growing ghost ray to the genuine shortcut system. It
satisfies the specific counting, branch-geometry, and itinerary-equidistribution
axioms Ax1-Ax3 of L32, with their stated slack, while having a divergent orbit.
It therefore defeats a no-divergence proof from those axioms alone. It does not
defeat every statistical or sign-independent argument: additional arithmetic may
exclude the ghost, and applicability must be checked against the actual inputs.

The bounded-storage coasting witness has density 17/27, runs at most 2, and
rational center 2,273,747,284/5,077,565. Scaling by the denominator realizes the
recorded affine 27-cycle of 3n + 5,077,565; see the
[denominator-fibration discussion](../wiki/research/spine_potential/no_divergent_orbit_l529/leads/denominator_fibration/_index.md)
and L307's floor-cell calculation. It tests claims that the corresponding word
or storage constraints alone exclude that schedule. A periodic affine witness is
not a divergent integer orbit of 3n + 1. To use it against a proposed divergence
argument, identify the step that wrongly extends the conclusion to the witness
or discards a necessary restriction.

### Information and certificate cost

For an interval-cover certificate excluding a lattice of spacing g, if each leaf
meets at most two g-cells then at least N_occ/2 leaves are needed, where N_occ
counts occupied cells. This is useful before a costly construction when the
occupancy and leaf assumptions can actually be established. The
[corner block-compression record](../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/block_compression.md)
keeps the important limitation: its >= 2^67.09 interval figure against the
2^64.44 census ceiling is conditional on an open finite-net transfer. The
infinite IFS attractor does not by itself supply finite occupancy. Its
parity-cylinder counts are measurements, with no held certificate-size floor.
These records do not rule out every cover method or a different compression.

For a realized contiguous factor V with endpoints y, z, the carry identity is
S(V) = 2^{A(V)}z - 3^{K(V)}y. A Z-linear combination of such carries reduces to
endpoint expressions. The
[carry-collapse record](../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/doors/corner_window/carry_collapse.md)
uses this to test the stated class of corner instruments claiming new defect
information from carry bookkeeping alone. Perform the substitution and identify
what remains: a bound on endpoints may be useful, but the identity alone has not
supplied it. Degree one is not a ban on every proof involving a linear
expression; higher degree alone supplies no evidence of success either.
