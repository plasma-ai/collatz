---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/normalized_transfer
title: "Native fractional contraction and its unpaid damping"
desc: "A strict ternary contraction survives low-state repair but applies to a damped coefficient series rather than the required full inverse-density determinant."
tags: []
sources: []
created: 2026-10-28T22:55:58Z
updated: 2026-10-28T22:55:58Z
---

# Native fractional contraction and its unpaid damping

***

The following is a tested repair of the quantitative link in
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/_index|the joint Schur sketch]].
It is an author-recorded norm calculation, not the bound in L10296.

Let R send a finitely supported coefficient vector f on positive integers
to its native successor vector. For 3x+1,

    (Rf)_y=f_(2y)+1_(y=2 mod3) f_((2y-1)/3).

Use ||f||_*^2=sum_x sqrt(x)|f_x|^2. Distinct output rows use disjoint
input coordinates, so weighted Cauchy--Schwarz is sharp row by row. For
P=R/sqrt(2), the squared row norm is

    kappa_y=(1/sqrt(2)+1_(y=2 mod3)sqrt(3y/(2y-1)))/2. the row-norm identity

After retaining the finite outputs y<5 separately, the sharp uniform bound
is at most

    kappa_5=(sqrt(1/2)+sqrt(5/3))/2 < 1.

For the collision rows tending to infinity, it tends to
(sqrt(2)+sqrt(6))/4<1. The analogous quinary limit is
(sqrt(2)+sqrt(10))/4>1. More generally the limiting squared norm for
the x^alpha norm is (1+3^alpha)/2^(alpha+1); its derivative at alpha=0
is (1/2)log(3/4), whereas the native-five derivative is (1/2)log(5/4).
This is an actual arithmetic distinction, not an appeal to positivity.
The finite-output repair can be completed: set w(2)=1 and keep
w(x)=sqrt(x) otherwise. The squared P-row norms at outputs 1 and 2
then become 1/2 and 3/4. All other rows are unchanged. Thus P really is
globally strictly contractive in sum w(x)|f_x|^2, with squared norm at
most kappa_5. No source head or low output is discarded. The normalized
joint endpoint map P tensor P=R2/2 has the corresponding product bound
in the tensor norm. This is the strongest version of this norm repair
proved here; it still has the normalization problem below.

**False repair:** applying that contraction to the undamped native reset.
Already the ONE ordinary input 3, whose successor is 5, has

    ||R delta_3||_*^2 / ||delta_3||_*^2=sqrt(5/3)>1.

More fundamentally,

    P^t delta_n=2^(-t/2) delta_(x_t),

so a resolvent estimate for P bounds a geometrically DAMPED time series.
The requested F_N has no such damping. Restoring it costs a factor
2^(t/2); it is not a source-dependent bounded coboundary. The joint
version loses a factor 2^t. The complete matrix formulation the finite-cover identity does not
erase these factors.

A complete-density first test of the suggested automatic complement refund
also fails. At N=1 the density is 3. Two distinct spatial columns have Gram
3I_2; the physical sum/difference change of basis gives 6I_2. The normalized
sum has energy 3, the physical sum has energy 6, and the complementary
cross entry and its Schur refund are zero. Thus a division by sqrt(2)
cannot be advertised as a free Schur gain. This is a test of the proposed
refund from positivity alone: the sum here is the sum of the orthogonal
INPUT columns, not the native image of that sum. It does not assert a
two-column native intertwining or that both preimages occur together in
one injective orbit. The single-input source3 expansion already applies
to an actual orbit head.

The signed3- positive cycle5 is accepted: P^3 delta_5=2^(-3/2)delta_5,
while R^3 delta_5=delta_5. Discarding that distinction would incorrectly
turn a norm estimate into an orbit decay theorem. Native-five prefixes
continue to be finite controls, not divergence evidence.

**Strongest repair still open:** retain the complementary weighted
covariances and prove they pay the normalization in the scalar-compatible
native determinant. Neither the row-norm identity, generic positive matrices, nor the finite-cover identity
supplies this. Replacing the inverse-density Gram by the fractional
coefficient norm is invalid. No bound for that compensation is claimed.
