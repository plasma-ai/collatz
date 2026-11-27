---
name: theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/_proof
desc: "A complete support census combines low-rank, autonomous, and fixed-chain rate arguments."
tags: []
sources: []
created: 2026-10-27T11:50:49Z
updated: 2026-10-27T11:50:49Z
---

# theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/_proof

***

## Counter conventions and coverage

Use the maps and actual canonical initialization of the statement.
A support row is encoded by a nonzero three-bit mask. Zero readout has
mask in {1,3,5,7}, odd readout in {3,5,6,7}, and each auxiliary row
has mask 1 through 7. There are 4*4*7^4=38416 labelled choices.

For each choice, first close {0} under all dependencies and restrict to
that coordinate set. Explore the finite automaton of images of its
Boolean subset maps, starting at the full power set. Every reachable
image is explored; the least cardinality and a word attaining it are
therefore exact. The separate closed-cut pruning algorithm agrees on the
rank-two cases. The counts are 31493 of rank two, 6274 of rank three,
427 of rank four, and 222 of rank five. [[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_index|L5984]] excludes the first
two classes for every finite weight assignment.

The 649 residuals have 198 chain images, 93 complementary diamonds,
136 other diamonds, and 222 rank-five images. A chain means its two
middle subsets are comparable by inclusion; the diamond subsets are
incomparable. Complementary means disjoint with union all three coordinates.
The exact census, reset words, phase images, and every reduction are
recomputed by the [evidence](evidence/_index.md).

## Rate arguments

The [autonomous-auxiliary proof](autonomous_auxiliaries.md) covers every
profile whose four auxiliary rows omit coordinate 0. Two max counters
have fixed coordinate rates; the readout is a scalar clipped walk between
linear barriers. It can have a last-digit rate rather than one constant
rate. This covers 1296 supports in total, of which 78 are in the residual:
12 chains, 20 complementary diamonds, 28 other diamonds, and 18 rank-five
profiles.

The [feedback proof](feedback.md) covers 18 additional anchored chains,
two labelled versions of a three-cycle, and 24 middle-readout chains
driven by an autonomous lower coordinate. It gives the exact support
hypotheses, a finite spread estimate, and an explicit moving-floor comparison.
The [ordered-lane lemma](ordered_lanes.md) supplies an additional general
sufficient rate condition, but is not used to pretend inverted drifts are
impossible.

The [fixed-chain proof](fixed_chains.md) covers the remaining 142 chains:
70 have an odd minimum reading self and the top coordinate; 72 read all
three coordinates. In the latter case the lower pair either has ordered
self drift or collapses to a common rate. A common moving ceiling treats
the top cap, including its interaction with the outer zero floors.

Thus every one of the 198 residual chain profiles is covered, with no
weight bounds. The disjoint chain counts are 12+18+2+24+70+72=198.
Subtracting the autonomous nonchain cases leaves 73+108+204=385 profiles.
The retained asset lists these profiles; the checker reconstructs and
compares the list rather than accepting it as a cached verdict.

## Actual integer consequence and limits

Every covered rate law uses a fixed finite automaton independent of the
fairness tolerances. The sequential uniformly fair formulation implies
the quantitative one by a diagonal counterexample argument.
[[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_index|L5348]] gives a nonempty closed support of actual fair expanding
integer endpoint pairs. Choose a source state of minimum readout rate.
The target stays in that support and has at least that rate, while its
binary length is multiplied asymptotically by a fixed q>1. Since the
coefficient of length in W is 1 and all readout rates are nonnegative,
W must increase along one such actual segment. Some constituent edge
therefore violates weakness.

This step uses one positive integer and its actual successive encodings.
It does not replace the orbit by a density or a 2-adic tail. Distinct
expanding finite segments do not assert an unbounded orbit. The proof
allows bounded 3x-1 and 5x+1 cycles and makes no control-map divergence
claim. The arithmetic consumer and the rate proofs are author-recorded;
no independent verification of the resulting obstruction is claimed.

Diamond images can select two incomparable cuts whose order is not
determined by the bits alone. Rank-five images can retain three actual
levels. No theorem here resolves their weighted selections, and no
universal counter model is supplied.
