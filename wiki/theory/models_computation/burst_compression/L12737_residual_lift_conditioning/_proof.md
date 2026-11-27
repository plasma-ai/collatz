---
name: theory/models_computation/burst_compression/L12737_residual_lift_conditioning/_proof
title: "An exact real bound for a complete residual lift \u2014 argument"
desc: "Exact argument, qualifications and finite evidence for the stated proposition."
tags: []
sources: []
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T01:34:00Z
---

# An exact real bound for a complete residual lift — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|the complete profile conventions]].

For coefficient vector alpha in the row-basis chart,
||f||_2^2=alpha G_F alpha^T and ||lift(f)||_2^2=alpha G_L alpha^T.
The generalized Gram operator is positive definite. Its largest
eigenvalue is at most its trace, so

    ||lift(f)||_2^2<=tr(G_F^(-1)G_L)||f||_2^2.

Within a coordinate polynomial, the coefficient l1 norm is at most
sqrt(w) times its l2 norm. Also ||f||_2<=sqrt(m)||f||_infinity.
These two inequalities prove the bound. An invertible basis change
conjugates the generalized operator, so its trace is unchanged.

For comparison, the unit-pivot history gives the uncancelled path
recursion p_v=sum_w |a_(v,w)|p_w, with p=1 on free variables, and the
valid bound H<=F max_k sum_e p_(k,e). The exact signed substitution
matrix can improve this further. The trace bound restricts the real
operator to the actual residual kernel; it neither prices an integral
coset representative nor bounds the residual minimum.

Six complete residual congruence lattices and eighteen retained sections
are reconstructed. On the irregular n=10,t=1 rank-one chart the odd
residual minimum has more than 425 bits, while the proved real lift
factor is below 2^9. At t=2 a retained odd residual vector has norm
below 2^38 and lift factor below 2^13. The large first cost lies in
residual acquisition in that chart. No uniform acquisition estimate follows.
