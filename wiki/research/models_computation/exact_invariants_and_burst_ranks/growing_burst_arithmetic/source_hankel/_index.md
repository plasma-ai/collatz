---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel
title: "Signed burst forms and affine source Hankel rows"
desc: "A one-original Hankel construction with cofinal nonvanishing and an open primitive-height estimate."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T22:34:01Z
---

# Signed burst forms and affine source Hankel rows

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/boundary_tests|boundary_tests]]: Native boundary models, repeat charges, decoder counterexamples and the limits of positive products.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/evidence/_index|evidence/]]: Exact integer and rational checks of signed bases, primitive affine Hankel rows, native controls and failed cheaper bounds.

[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/source_hankel/height_gap|height_gap]]: Exact primitive Hankel prices, counterexamples to monotone gain, and the open scaled transport estimate.

***

The target is [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]],
the absence of a divergent positive Collatz orbit. This sketch is open.
Its new operations are recorded at author standing, with the reciprocal
premise's standing unchanged. A bounded-alphabet success alone would leave
unbounded odd runs and even tails untreated.

## Complete source sketch

1. Keep one positive odd original n_0 and all complete bursts, including
   their exact intermediate valuations. Set A_r=sum_{i<r}k_i,
   E_r=sum_{i<r}e_i, alpha=log_2(3) and H_0=log_2(n_0+1).
   The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/_index|exact burst identity]] gives
   H_r=H_0+(alpha-1)A_r-E_r+kappa_r. On a distinct trajectory,
   [[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000]]
   bounds kappa_r at author standing. Divergence therefore forces
   (alpha-1)A_r-E_r to tend to infinity.
2. A sufficient source bound A_r<=(1+epsilon)H_0+C_r need only make
   (alpha-1)C_r-E_r bounded above cofinally. In particular the critical
   rate C_r<=r/(alpha-1)+O(1) suffices. Strictly subcritical slope is
   unnecessary; a positive unbounded residual such as sqrt(r) is not enough.
   **[GAP 1]** The fixed-dimensional estimate L5196 supplies no such
   dependence on r for its fully descended constants.
3. On the test class e_i=1 and k_i in {2,3},
   [[theory/models_computation/growing_burst_arithmetic/L8175_bezout_burst_basis/_index|L8175]]
   constructs signed nonzero forms with quadratic product gain on every
   tape, paying determinant height and both large-Q entry thresholds.
   It is not a positive partition and does not fall under L8171's
   obstruction. Its direct exceptional restriction loses the added gain.
   **[GAP 2]** Native compatible exceptions are still uncontrolled; a
   finite cover containing the same point at every level supplies no bound.
4. [[theory/models_computation/growing_burst_arithmetic/L8176_affine_hankel_source_rows/_index|L8176]]
   uses the normalized full-source identities W_t=V+q_t to construct
   affine Hankel polynomials at every order and arrival. Clearing all
   denominators and content, and pulling back through the initial odd run,
   gives a primitive row L(n)=an+b with source exponent one.
5. [[theory/models_computation/growing_burst_arithmetic/L8177_two_place_hankel_nonvanishing/_index|L8177]]
   supplies cofinally many nonzero leading determinants on any hypothetical
   divergent original, conditional on L6000. Its two-place argument also
   works for each fixed shifted window. This removes finite rational
   recurrence as an exceptional case; it supplies no size or frequency bound.
6. Every genuine nonzero row satisfies 2^{v_2(L(n_0))}<=H n_0, where
   H=|a|+|b|. **[GAP 3]** Find a native selection for which the proven
   precision minus log_2 H is unbounded on that same original. Such a
   selection would contradict the fixed n_0 and settle L529. The generic
   determinant norm estimate fails, and monotone leading-minor gain is false.
   The [priced determinant transport](height_gap.md) retains the scales.
   The [[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/_index|rectangular-image continuation]]
   supplies cofinal rank two at common good orders for every aspect and
   all conductors, plus a fully paid positive quadratic. Its selected
   primitive image-height estimate remains open.

The unrestricted sufficient input in step 6 is equivalent to L529 under the
retained reciprocal premise: it excludes every divergent original, while
L529 makes its premise empty. No strictly weaker keystone is claimed.
Cycles are the separate L526 problem.

## What the new operations change

The signed Bezout basis works with mixed labels, including nonperiodic finite
tapes. It removes the assertion that every new linear family is blocked
before entering the fixed-dimensional theorem. The exact exceptional-plane
calculation explains why this success alone does not close the source bound.
The generic gcd recursion also works for arbitrary positive offsets, but
its coefficient price is unbounded without a further estimate.

A product of positive prefix forms pays one source power per factor. The
Hankel construction instead cancels all degrees above one by its rank-one
source dependence. Cofinal nonvanishing then follows from two-place limits,
not from an assumption that each finite fitted recurrence must continue.
The remaining quantitative question concerns primitive coefficient height,
content transport and the spacing of useful orders or arrivals.

The rectangular family in
[[theory/models_computation/growing_burst_arithmetic/L8178_cofinal_rectangular_image_rank/_index|L8178]]
uses common increment minors to retain two independent affine images at
cofinally many orders, simultaneously for every admissible aspect. It
enables [[theory/models_computation/growing_burst_arithmetic/L8179_paid_positive_quadratic/_index|L8179's positive quadratic]]
without selecting which image is source-nonzero. On balanced pairs,
[[theory/models_computation/growing_burst_arithmetic/L8180_balanced_terminal_native_prime/_index|L8180]]
instead guarantees cofinal availability of a row nonzero at every integer
by a terminal residue modulo three. Neither operation gives the missing
height bound. The finite coefficient obstruction and its exact image repair
are retained with that continuation.

The [boundary tests](boundary_tests.md) retain the unsuccessful solenoid,
repetition, decoder and positive-product repairs at their actual scope.
Their failures do not refute native separation retaining all conductors.
The [height analysis](height_gap.md) records exact fixed-source counterexamples
and the complete price required by the surviving Hankel repair.

## Interfaces and published scope

| Interface | What is and is not supplied |
| --- | --- |
| content_crosslevel | Primitive affine original-source rows exist. Neither membership in the required delayed-zero image nor cofinal unbounded paid gain is proved. |
| variable_gap | No cheaper original with a full envelope or common future is constructed. A later Hankel window keeps the original coefficients. |
| pair_trace_r5 | No cofinal arrival, return or occupation estimate follows from finite prefix tests. |
| dimension_rates | The burst consumer requires a bounded critical residual. The signed basis pays entry but not exception descent. Hankel rows have source exponent one; their primitive height remains open. |

The [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|held fixed-form Subspace Theorem]]
keeps dimension, forms and exponent fixed. The
[[../library/evertse_ferretti_2013_quantitative_subspace/_index|quantitative twisted-height source]]
also has fixed data for each application. Neither supplies a growth estimate
for these changing native systems. The independent determinant construction
uses no unproved uniform extension of either theorem.

The linear algebra and determinant identities transport to other affine
constants. They were checked on the actual positive 3x-1 cycles through 5
and 17 and the positive 5x+1 cycles through 13 and 17. Native signed rows
may vanish there, and their normalized sequences fail a real-limit hypothesis
of L8177. Positive-one carry, multiplier three and distinct ordinary states
are the specific inputs to the full-source nonvanishing argument. No finite
five-map trace is evidence of divergence.

## Evidence and standing

The [local evidence](evidence/_index.md) replays every native guard and keeps
all original coefficients. It includes guarded tapes, long Mersenne bursts,
actual noncontracting prefixes, primitive short-chain reconstructions, and
all four affine cycle controls. Sources in different finite fixtures differ;
within each Hankel test the source remains unchanged over all orders.
Read the linked proofs for the universal statements. Finite tests certify
only their declared inputs and identities, and give no independent tier.
