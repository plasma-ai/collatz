---
name: theory/models_computation/burst_compression/L12110_universal_slack_one_pair_rank/_refutation
title: "Universal pair rank two at profile slack one — refutation"
desc: "Exact author argument with the original-pair scope and controls."
tags: []
sources: []
created: 2026-10-29T08:30:00Z
updated: 2026-10-29T08:30:00Z
---

# Universal pair rank two at profile slack one — refutation

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the fixed-word profile conventions]].

The universal rank-two statement is false at n=5. The local
word is

    00011111111101.

All bits outside the stated local window may be set to zero for this
finite witness. The exact saturated kernel has dim B_0=5, dim B_1=6,
and point rank one at both cutoffs. Its original-pair rank is one.
At t=2 its point rank is six and original-pair rank is two. Exact integral
unit elimination, residual HNF, and checks of every polynomial equation
and both full original integers certify these statements.

The obstruction is structured. For

    w_n = 0^(n-2) 1^(2n-1) 01,

the single Gaussian row R^2 from [[theory/models_computation/burst_compression/L12109_paid_constant_block_original_pairs/_index|the Gaussian construction]] is valid even though only its
length-(2n-1) support window is constant. Its exact shifted degree is

    mu=6-2n.

Hence R^2,YR^2,...,Y^(t-mu)R^2 are t-mu+1 independent coefficient
vectors in B_t. In the following cases a modular upper bound on the full
coefficient-kernel dimension is exactly this lower bound:

    (n,t,dim B_t) = (5,1,6), (6,1,8), (8,1,12), (10,2,17),
                   (12,2,21), (16,3,30), (20,4,39), (24,4,47).

It follows over Q, without assuming that a modular kernel lifts, that
the **entire** B_t is exactly the span of those shifts. Thus its evaluated
image is a line. Its original image is also a nonzero line. For the latter,
the Gaussian Q evaluation is, up to a nonzero factor,

    sum_m (-x)^m [n,m]_q,   x=t_M*q^(-2+1).

More generally for j<=n and either bit, 0<x<=z*q^(7n)<z*2^(-n), since
q^7<1/2. The absolute sum of the nonconstant terms is at most
sum_(m>=1)(nx)^m<1, since nx<=z/2<1/2. Therefore Q is nonzero.
This is an exact whole-body counterexample, not an
inference from one poor basis or one partially spanning family.

The modular dimension certificate uses the original zero-one coefficient
matrix. At n=5 it uses prime 65521; at the other displayed orders prime
3 suffices. The matching explicit lower bound certifies the rational
dimension. Bit-packed exact F_3 elimination avoids the slow dense rational
rank calculation. A proposed extrapolation of the threshold to every n
is not proved: at n=24,t=5 the simple modular upper bound is 49 rather
than the single-generator lower bound 48. No all-order formula is claimed.

Finite repairs are real: for w_10, t=3 gives pair rank two; for w_16,
t=4 does so. These two existence assertions are verified by retained literal integral rows; they assert no uniform height bound. Separately, the exact n=8 word 01100011111111111111100
has point and pair rank one at t=0,1 and pair rank two at t=2. The
n=10 word 11000001000111111111111110011 has no B_0 rows, a one-dimensional
B_1 with coefficient-l1 height about 2^429.716, and paid pair rank two
after increasing slack to 2; the reduced height then falls to about
2^43.535. This is another reason to allow degree and height to trade
together, rather than try to make the first nonzero cutoff uniformly cheap.

The general repaired requirement remains: choose the cutoff along the
unchanged word, and pay two rows in the **actual** coefficient lattice
whose original images are independent. No universal constant cutoff is
inferred, and no height theorem follows from these finite repairs.
[[theory/models_computation/burst_compression/L9976_paid_partial_point_transversality/_index|The paid zero-pair control]] remains relevant: a supplied partial point family can instead have
zero original image. Neither point rank two in an arbitrary subspace nor
function-field rank is being substituted for the required pair determinant.

The refutation is of this supplier shortcut, not of L528 or of a flexible-cutoff paid supplier. The displayed finite family does not prove that every constant cutoff fails. Its modular computation certifies rational dimension by matching an explicit rational lower bound; modular pair rank one alone would not suffice.
