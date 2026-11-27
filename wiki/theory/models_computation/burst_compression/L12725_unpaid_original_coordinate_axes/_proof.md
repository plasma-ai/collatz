---
name: theory/models_computation/burst_compression/L12725_unpaid_original_coordinate_axes/_proof
title: "Original coordinate axes cannot have a paid profile lift \u2014 argument"
desc: "The shared approximation congruence forces every nonzero original axis to exceed the full profile price."
tags: []
sources: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:15:00Z
---

# Original coordinate axes cannot have a paid profile lift — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]].

For every profile original pair (A,B), [[theory/models_computation/burst_compression/L9981_coefficient_profile_conditional_price/_index|L9981]] gives

    v2(B F_2(z)-A)>=W_n,
    max(|A|,|B|)<=5H(R)3^(E+2t)q^(n^2).

The series F_2(z) is a two-adic unit: its constant term is one and
all other terms have positive valuation. If B=0, the congruence forces
2^W_n to divide A; if A=0, unit multiplication forces 2^W_n to divide B.
A nonzero axis entry therefore has absolute value at least 2^W_n and
bit length at least W_n+1. Combining its size with the full height bound
gives

    log2 H(R)>=W_n-log2(5)-(E+2t)log2(3)-n^2 log2(q)
              =Credit(n,t).

The same divisibility argument applies with the actual precision after
verified division by an odd common factor. A triangular basis of a full
rank-two image necessarily has a nonzero axis row, so such a basis cannot
be the paid supplier. No failed basis-reduction search is used in this
lower bound.

The finite evidence computes unimodular HNF transformations of the
complete images and explicit integral axis preimages at (n,t)=(5,2),
(8,3),(10,3). The vertical generators have bit lengths 5138, 12492,
19181; their profile precisions are 3412, 8371, 12892. Each generator's
actual size gives a stronger lower bound on every lift. The raw HNF
preimage height is not itself used as a lower bound, and the affordable
nonaxis pairs on these same words remain valid.
