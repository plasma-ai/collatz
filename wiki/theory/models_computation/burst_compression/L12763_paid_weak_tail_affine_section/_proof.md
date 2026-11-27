---
name: theory/models_computation/burst_compression/L12763_paid_weak_tail_affine_section/_proof
title: "Paid weak-tail affine endpoint section — proof"
desc: "Complete author-recorded argument at the stated scope."
tags: []
sources: []
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Paid weak-tail affine endpoint section — proof

***

Use [the statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the full conventions]].


## Weak-tail original bound

For native three, 1<=S_j(z)<=Cstar=1/(1-z)=243/115. The literal head of
Q(z) is q^(n^2)Z_0, and its remaining absolute terms sum to q^(n^2)t(Z).
The numerator has the same terms multiplied by S_(M-k)(z). If Z_0=G>0
and t(Z)<beta G, then Q(z)>0. For p>=129 the head of P(z)-pQ(z) has
absolute value at least (p-Cstar)q^(n^2)G, whereas its remaining terms
have absolute sum at most (p+Cstar)q^(n^2)t(Z). Since
(p-Cstar)/(p+Cstar)>=beta, cancellation is impossible. Also

    |A_orig-pB_orig|
       <=(p+Cstar)3^E q^(n^2)(G+t(Z))
       <2(p+Cstar)3^E q^(n^2)G.

This is a direct bound on the complete original values. It does not omit
any native denominator or replace the integral lift by a rational one.

## Rounding in the complete affine fibre

The vector m v-m g_0 s belongs to the real span of Lambda_0. Write it as
sum_i alpha_i b_i, and choose integers c_i with |alpha_i-c_i|<=1/2.
Then Z=m v-sum_i c_i b_i is an integral complete row, has Z_0=G=m g_0,
and satisfies

    t(Z)<=G eta+(1/2)sum_i t(b_i)=G eta+R<beta G.

The last strict inequality is the definition of m; it holds even when
R/(g_0(beta-eta)) is an integer. The elementary floor inequality gives
G<=g_0+R/(beta-eta). The weak-tail bound proves the original assertions.
The real reference s is not cleared by a common denominator; all rounding
occurs in the complete integer fibre. Uniform estimates for g_0, R and
beta-eta are separate unproved inputs.
