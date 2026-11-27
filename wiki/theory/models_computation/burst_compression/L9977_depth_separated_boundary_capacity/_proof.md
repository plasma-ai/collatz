---
name: theory/models_computation/burst_compression/L9977_depth_separated_boundary_capacity/_proof
title: "A depth gap and cheap shift capacity force two boundary directions \u2014 argument"
desc: "Exact author argument, with its mathematical scope and controls."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:10:00Z
---

# A depth gap and cheap shift capacity force two boundary directions — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed-word conventions]].

Let nu be the least degree of a nonzero row of G'. For d<nu, beta is
injective on K_d as a Q-linear map. Put

    B_n=max_(1<=k<=2n) Phi(n+1-k) <= n(n+1)/2.

If beta(K_d) has function-field rank one and its first coordinate is
nonzero, the projection to R_0 is injective, so dim K_d<=d+1. If all
first coordinates vanish, only the bound dim K_d<=d+B_n+1 follows,
since f_R has that degree bound. The first-coordinate hypothesis must
be stated when using a d+1 bound. Without that hypothesis the larger bound is required.

The same argument applies directly to a supplied independent cheap
family R_1,...,R_r, of degrees d_i<=d. Its shifts through degree d span
a Q-space of dimension

    C=sum_i(d-d_i+1).

They have the same function-field beta image as the family. Therefore,
if d<nu, either of the following proves beta rank two **on those rows**:

    C>d+B_n+1; or
    C>d+1 and some R_i,0 is a nonzero polynomial.          (S)

This closes a logical gap in passing from the entire K_d to the cheap
rows selected by a height theorem. It is not enough that an arbitrarily
expensive direction elsewhere in K_d has the desired image.

This criterion proves only polynomial boundary rank. It does not bound the two-adic order of a nonzero boundary determinant at 8/9, and requires a separately proved depth separation d<nu. The zero word has nu of order n^2/4, so the unconditional cutoff near 7n^2/6 in L9974 does not automatically give this separation.
