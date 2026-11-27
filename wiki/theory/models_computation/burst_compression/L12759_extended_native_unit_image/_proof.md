---
name: theory/models_computation/burst_compression/L12759_extended_native_unit_image/_proof
title: "Extended native unit minor and image index — proof"
desc: "Complete author-recorded argument at the stated scope."
tags: []
sources: []
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Extended native unit minor and image index — proof

***

Use [the statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the full conventions]].


Reverse rows by a=n-i, now 0<=a<=n, and use even columns k=2c,
0<=c<=n. Put H_a=9n-3a. At a general column k=2a+d, subtracting
s_k+Phi(i-k) from its value at k=2a gives

    floor((d-1)^2/4)+C_(H_a)-C_(H_a-d).

For d>=0 this is nonnegative. For d<=0 the cumulative difference is at
least d, so the expression is at least floor((d+1)^2/4)>=0. Thus the
upper normalization maximum is attained at k=2a, including row zero
and both values of epsilon_(6n). In even columns the exponent of h is

    (c-a)(c-a-1)+C_(H_a)-C_(H_a-2(c-a)).

It vanishes on the diagonal and is positive when |c-a|>1. The entry
(a,a+1) can be a native unit only if epsilon_(H_a-2)=epsilon_(H_a-1)=0.
The opposite entry (a+1,a) can be a unit only if
epsilon_(H_a-3)=epsilon_(H_a-2)=1. Hence no opposite adjacent pair is
simultaneously a unit. Every nonidentity tridiagonal permutation contains
such a pair; the determinant modulo b is its nonzero diagonal product.
This extends the imposed-row argument of L12753 to the actual row zero,
including epsilon_(6n)=1.

Project the full image A_plus Z^(2n+1) to the imposed n rows. Its image
is A Z^(2n+1), and the fibre over zero is u(Lambda) in the remaining
coordinate. The lattice index identity is I(A_plus)=I(A) h_0, where
u(Lambda)=h_0 Z. Both indices are native units, so b does not divide h_0.
Reduction of u/h_0 modulo b^(12n+3) is therefore surjective. Its kernel
has index b^(12n+3). A basis cannot lie in this proper sublattice; a row
outside it has v_b(u)<=12n+2 and thus delta_b<=12n+2 because all individual
terms are integral. L12758 applies. No basis-norm estimate follows.
