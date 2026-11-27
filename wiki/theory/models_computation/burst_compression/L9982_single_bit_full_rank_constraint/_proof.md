---
name: theory/models_computation/burst_compression/L9982_single_bit_full_rank_constraint/_proof
title: "One binary increment changes n independent local constraints \u2014 argument"
desc: "Exact author argument, with its mathematical scope and controls."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:10:00Z
---

# One binary increment changes n independent local constraints — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed-word conventions]].

Take the zero-word kernel G_0 and change only epsilon_M from zero to one.
Then

    T_1(i,k)=Y T_0(i,k) if k<=i-1, and T_0(i,k) otherwise.

The difference on its first n columns is lower triangular with diagonal
Y-1. It has rank n over Q(Y), and also after evaluation at q=8/9.
Every row in G_0 intersect G_1 must therefore have its first n
coordinates zero. On the remaining n+1 coordinates, T_0 is a scaled
Gaussian Vandermonde matrix at distinct nodes; it has rank n. Hence

    rank(G_0 intersect G_1)=1.

This is an all-order counterexample to paying a single quotient equation
per exceptional bit, or repairing the new kernel solely within the old
periodic span. It is not a failure of the actual center body. The center
words here are different finite fixtures across n, not a fixed source. The field-rank identity is a structural counterexample, not a hypothetical positive orbit.
