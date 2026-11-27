---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/circuits
title: "Canonical circuit prices and the remaining degree bound"
desc: "Primitive circuits recover full point rank with Mahler control; cofinal paid degree and integral minimal-basis bounds remain open."
tags: []
sources: []
created: 2026-10-29T09:35:00Z
updated: 2026-10-29T09:35:00Z
---

# Canonical circuit prices and the remaining degree bound

***

Use [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word coefficient profiles and complete original prices]].
[[theory/models_computation/burst_compression/L12111_primitive_circuit_specialization/_index|Primitive fundamental circuits]] give full point rank by choosing any column
basis nonsingular at q=8/9. There is no further specialization gap for this
family. The remaining obligation is its actual degree and height price, not
nonvanishing of every minor. All arguments and finite checks are author-recorded.

## Conditional supplier

For a primitive circuit b, put

    a=max_(b_k!=0)(o_k-ord b_k),
    t=max(0,max_(b_k!=0)(a+deg b_k-s_k)).

Then Y^a b lies in L_t. If a is negative, this divides only a common
monomial, and every resulting coordinate still has nonnegative order. The
shift leaves coefficient norms and point independence unchanged. Since
s_k-o_k<=nk-k^2/2<=n^2/2, the coordinate spans satisfy

    span(b_k)<=n^2/2+t.

The circuit bound gives log2 H<=n^2/2+t+log2(n!). Thus
[[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|the full profile price]] charges these rows at most

    2t log2(3)+log2 H <= (1+2log2(3))t+n^2/2+log2(n!).

If, for each one fixed infinite word, circuits spanning the point kernel
exist cofinally with t<=alpha n^2+O(n), where

    alpha < (118-66log2(3))/(1+2log2(3)),

then the resulting surplus tends to infinity. The threshold is about 3.21.
[[theory/models_computation/burst_compression/L9978_general_original_rectangle_consumer/_index|Full original-pair rank and the integer consumer]] would then exclude the
fixed rational source. This is a conditional increasing-ramp supplier, not
arbitrary-H2 extraction. Two paid independent original pairs would also suffice,
but two independent point vectors alone do not.

**Open degree input.** The paid cofinal cutoff is unproved. An n by n minor
can have cubic exponent spread from convex assignment costs, while its exact
common gcd can remove that spread in the constant-word Gaussian case. Neither
the unreduced spread nor extrapolation from a finite sample proves a lower
bound for all primitive circuits, all supports, or all cofinal orders.

## Exact fixed-word checks

The retained checker uses the fixed word epsilon_j=popcount(j) modulo two,
the full prefix for that word, J={0,...,n-1}, and each extra column k=n,...,2n.
It computes every cofactor, divides the common polynomial gcd exactly, checks
all polynomial kernel equations, and computes point rank over Q at 8/9.
It also performs integer leading-term cancellations on the first two, three,
and all n+1 rows, with exact scalar-content division. The results are:

| n | fundamental circuit cutoffs | gcd after monomial removal | maximum reduced-family cutoff | maximum reduced-family log2 H |
|---|---|---|---|---|
| 4 | 8,11,14,16,19 | (Y-1)^3 | 15 | 6.476 |
| 5 | 16,19,24,29,32,36 | (Y-1)^4 | 32 | 8.340 |
| 6 | 30,35,39,44,50,54,59 | (Y-1)^5 | 49 | 12.756 |
| 7 | 49,55,61,66,73,79,85,92 | (Y-1)^6 | 78 | 17.552 |

All 26 circuits and all twelve cancellation families retain their full
respective point ranks. Logarithms are descriptive rounded values; the checked
coefficient norms, gcds, identities, degrees and ranks are exact. The reduced
family uses all n+1 rows in the last two columns of the table. Different support
choices may be cheaper: this fixed pivot set is not an optimum over supports.

For n=6, the two-row and three-row cutoffs are (30,31) and (30,31,32), with
maximum log2 H about 10.488 in either family. For n=7 they are (49,54) and
(49,54,53), with maxima about 13.381 and 16.814. These partial families have
point rank two and three. Their original-pair ranks are not computed here;
[[theory/models_computation/burst_compression/L9976_paid_partial_point_transversality/_index|the partial-image obstruction]] remains applicable.

The checker reconstructs the objects from their specifications and writes no
files. It is the circuit leg of [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/evidence/_index|the executable evidence]]. These finite checks do not prove a cofinal
supplier or recompute complete original pairs for the new circuit families.

## Repairs and their exact missing inputs

**Mixed supports.** Leading-term cancellation sometimes reduces the degree.
It uses integer cross-multiplication and exact scalar division, preserving the
point span at q. It constructs a basis only for the circuit-generated Q[Y]
submodule. It does not prove integral saturation, minimal Forney indices, or a
canonical division of higher-rank Plucker data. Its uniform joint degree and
coefficient bound remains open.

**Minimal bases and Mahler measure.** A bound on the wedge is not itself a
bound for the needed integral representatives. A usable arithmetic-slope
argument would have to specify its metric, integral lattice, section theorem,
and quantitative cost for the two original directions. No such theorem is
proved or imported. Exact minimal-basis Mahler computations at the four small
orders and for the held order-12 full-body rows remain unperformed. The
cancellation check is a limited first probe and is not that computation.

**Constant-block factorization.** The displayed common gcds are exact for the
chosen fixed-base families. A proposed Vandermonde product over constant
blocks still needs a divisibility proof for every consumed minor and a bound
on the resulting cutoff. That full block-product comparison is unperformed.
[[theory/models_computation/burst_compression/L12109_paid_constant_block_original_pairs/_index|The existing constant-block theorem]] remains restricted coverage.

The best broader repair is still an integral joint section at a flexible
paid cutoff, or short-row selection that avoids the original zero fibre.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/methods|The boundary charts, residual equations and lift controls]] specify what
that repair must retain. In particular x=K(2y+z), with z odd, forces |x|>=K;
small quotient data does not pay a generic lift. The Mahler argument removes
the extra coefficient estimate only for the stated canonical circuits. A
change to a minimal or saturated basis restores an unproved arithmetic step.

## Controls and whole-target coverage

Every row is integral before evaluation. Common polynomial or scalar division
is exact; all equations of any selected proper module remain separate duties.
Full-profile circuits are not silently placed in the center-six dimension-60
subspace of its dimension-66 containing kernel. The complete original prefix,
native-three denominator and the same fixed rational source are unchanged.

The circuit algebra also works at the other odd base. Native five still
requires q=8/25, 25^D and the full 5^E, with leading profile credit
118.5-66log2(5)<0. The positive signed-three and quinary cycles and the
zero-original-image controls remain in the existing evidence. Positive-three
arithmetic enters at the full consumer price, not in the generic algebra.

The distinct H2 extraction, arbitrary no33 and three literal arbitrary-tape
nonvanishing gaps remain open and fully priced in
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/_index|the whole supplier sketch]]. L528 is open. An exact implication involving
a different recognized published open problem is not known.
