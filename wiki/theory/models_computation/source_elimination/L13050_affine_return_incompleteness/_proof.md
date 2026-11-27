---
name: theory/models_computation/source_elimination/L13050_affine_return_incompleteness/_proof
title: "Affine-only adjacent-return closure misses ordinary mergers: proof"
desc: "Two positive ordinary pairs merge literally although no pair of native word maps agrees affinely; one also has no smaller equal-slope adjacent return at any clocks."
tags: []
sources: []
created: "2026-10-30T01:15:49Z"
updated: 2026-10-30T01:27:00Z
---

# Affine-only adjacent-return closure misses ordinary mergers: proof

***

For words native at the two fixed ordinary inputs, write their affine
maps on the formal pair (x,x+1) as

    F(x)=(3^a*x+B)/2^r,
    G(x+1)=(3^b*x+C)/2^s.

Equality, or an identically constant difference, requires equal slopes.
Unique factorization gives r=s and a=b. Thus all independent-clock
possibilities reduce to synchronous equal-odd-count prefixes.

For the actual pair (7,8), exact replay of the first ten letters gives
strictly positive source-minus-head odd count at each positive prefix.
At clock 10 the states are both 2, with maps

    F(x)=(243x+347)/1024,
    G(x+1)=(81x+1481)/1024.

Their difference is 162*(x-7)/1024, so this is a literal merger at the
ordinary input, not an affine identity. Once the literal states agree,
they follow identical letters forever. The odd-count difference remains
1, excluding every later equal slope. Empty words have different
constant terms. Hence no pair of native words gives an affine merger
identity at any clocks.

For (126,127), the exact finite paths first merge at 2 at clock 68.
The common prefix enumeration gives exactly two positive synchronous
equal-slope adjacent returns before that merger: minima 205 at clock 12
and 154 at clock 14. Both exceed 126. Its odd-count difference at the
merger is 5 and remains 5 thereafter. A same-slope exact merger earlier
would already have been a literal merger, which the finite replay
excludes. These facts rule out both stated affine-only closure options
at every future clock, without extrapolating a finite search horizon.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/evidence/_index|exact checker regenerates both complete finite paths and their affine data]].
No positive counterexample to Collatz is asserted: both literal mergers
are displayed. A sound constructor may use numerical cancellation,
true source descent, or another paid original. For example, at every
positive x=7 modulo 128, the native words OOOEOEE and EEEOEOE give
(81x+73)/128 and (9x+65)/128, both below x. This guarded repair does
not require an affine merger or an adjacent return.
