---
name: research/models_computation/weak_proper_interpretations/sparse_support_geometry
desc: "Support and monomial-lane exclusions leave 175 specified profiles that would need weighted clock and phase comparisons on this route; L8281 excludes every profile without them."
tags: []
sources: []
created: 2026-10-27T11:57:14Z
updated: 2026-11-17T00:21:39Z
---

# research/models_computation/weak_proper_interpretations/sparse_support_geometry

***

## What the support reduction establishes

The [[research/models_computation/weak_proper_interpretations/counter_construction|construction]] asks for a proper weak
value W=L+p_0 from three constant-free floored counters. Its zero readout
is max with a self edge of weight at least -1; its odd readout is the sole
min with at least two arguments. The four auxiliary rows are max rows.
No such model exists: [[theory/models_computation/weak_proper_interpretations/L8281_floored_lattice_length_obstruction/_index|the floored lattice obstruction]]
excludes every floored counter of this format through L8280's finite-phase
rates, and `Collatz.L5980.not_weak` excludes it without rates. The
reductions below are kept as exact support calculations.

[[theory/models_computation/weak_proper_interpretations/L5984_low_boolean_rank_counter_obstruction/_index|L5984]] proves finite-state fair-word rates whenever a product of the
readout-relevant Boolean maps has image cardinality at most three. Weighted
reset errors, changing two-group domains, and zero floors are explicit.
[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/_index|L5985]] covers autonomous auxiliaries and all residual fixed chains.
These author exclusions consume [[theory/models_computation/weak_proper_interpretations/L5348_closed_endpoint_support/_index|L5348]] for the arithmetic comparison
of actual finite integer segments. They have no independent rate/support
audit and use none of L5342's unreviewed rate or smoothing steps.

| Support family | Profiles | Scope |
|---|---:|---|
| Readout-relevant rank two | 31493 | Low-rank proof |
| Readout-relevant rank three | 6274 | Low-rank proof; includes 392 with only two relevant coordinates |
| Residual rank-four chains | 198 | Autonomous, anchored, cyclic, forced-pair, and fixed-chain arguments |
| Further autonomous nonchains | 66 | 20 complementary diamonds, 28 other diamonds, 18 rank-five images |
| Complementary diamonds outside the preceding rows | 73 | Part of the 385-entry list |
| Noncomplementary diamonds outside the preceding rows | 108 | Part of the 385-entry list |
| Rank-five images outside the preceding rows | 204 | Part of the 385-entry list |

The total is 38416 labelled supports. The exact residual list and a
reconstructible finite necessary formula are retained with
[[theory/models_computation/weak_proper_interpretations/L5985_three_counter_support_reduction/evidence/_index|the support-reduction evidence]].
The reduction imposes no bound on weights or initialization. Broader
operation patterns and dimensions are outside this census.

The separate [[theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/_index|monomial auxiliary theorem]]
applies to 210 entries of that list: 180 with a swapping digit and 30
with identity auxiliary permutations. Its weighted proof first bounds
the readout above the auxiliary minimum, then uses exact clipping of
their difference. Identity lanes require a moving-cap comparison and
floors require a separate argument. The arithmetic premise is L5347's
sandwich at author standing. This leaves 175 entries outside the held
arguments, not 175 certified feasible constructions.

## The exact failure of a two-group shortcut

With zero weights, supports

    S_0=({0},{1},{2}),
    S_1=({0,1},{1,2},{0,2})

have minimum image {empty,{1},{1,2},{0,1,2}} under the word 11.
The input (0,20,10) is fixed by 11, so three actual levels survive.
The two-level conclusion of the rank-three proof is false at rank four.
The fixed-chain proof handles these levels by drift comparisons and
collapse; it does not discard one of them.

Likewise, the diamond image {empty,{0,1},{1,2},{0,1,2}} has overlapping
middle cuts. A diamond is not automatically a partition of the coordinates.
Its numerical level ordering may carry information absent from the erased
Boolean maps.

## Diamond coordinates and the weighted gap

For a diamond image {empty,S,T,D}, choose coordinates i in S\T and
j in T\S. The exact zero-weight reset output can be represented by two
numbers x,y, with values

    x on S\T, y on T\S,
    max(x,y) on S intersect T,
    min(x,y) outside S union T.

The first test checks this identity on all six strict coordinate orderings
for every one of the 181 residual diamonds. The ordered pair of cuts
evolves in a finite deterministic automaton. Its reversal (T,S) is reachable
in 112 cases and is absent in 69. These counts and the exact reset words
are recomputed, not inferred from random weighted trajectories.

The erased cut automaton alone does not determine which numerical lane is
higher. L5987 supplies the weighted recurrence and clipping estimate only
under its explicit auxiliary-permutation hypotheses. For the remaining
profiles, an order-N translation or selection error cannot be discarded.
The [[research/models_computation/weak_proper_interpretations/transfer_barriers/phase_continuation|three exact clock and phase examples]]
refute a blanket common-spread extension and specify the
readout-envelope input this route would need. No explicit construction
satisfies the four actual comparison invariant sets, since L8281 excludes
the format.

Every one of the 204 rank-five residuals has an exact reset witness with
three distinct real levels. For example supports ((1,2,4),(3,4,3)), word
11, and input (0,10,20) give output (0,10,20) and image {0,2,4,6,7} in
bit-mask notation. Thus treating these as two levels fails its first test.
A separate three-level comparison is needed; no general pooling theorem
is assumed.

## What finite-state transfer does and does not repair

[[theory/models_computation/weak_proper_interpretations/L5983_finite_state_fair_word_transfer/_index|L5983]] proves the joint stationary law of a DFA state and its next
fixed-length block on uniformly fair words, including periodic components.
It also transfers graph-directed sub/superadditive envelopes when their
stationary expected width is sublinear. This closes the conditioning gap,
but does not supply that width or justify a phase chosen by weighted values.
The exact dependency sandwich has no per-block defect; it alone is still
insufficient to prove arbitrary sparse rates.

Floors need their own comparison. The scalar unfloored map x->x-1 has
rate -1, while its zero-floored counterpart has rate zero, despite zero
internal spread. A failed uniform sublinear bound also does not, without
another argument, give a positive-density set of linear failures.

The [[research/models_computation/weak_proper_interpretations/failed_sparse_models|retained finite fits]] show why
large initial credit can imitate weakness. Their failures sharpen the
necessary formula but do not settle any residual profile. RSC for
floored min/max counters follows from [[theory/models_computation/weak_proper_interpretations/L8280_finite_phase_fair_word_transfer/_index|finite phase transfer]],
and L8281 excludes the finite invariant construction, both at author
standing. Boundedness of all positive integer orbits remains open.
