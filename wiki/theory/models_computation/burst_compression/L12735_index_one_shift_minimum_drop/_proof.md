---
name: theory/models_computation/burst_compression/L12735_index_one_shift_minimum_drop/_proof
title: "The last profile minimum can decrease at shift index one \u2014 argument"
desc: "Exact argument, qualifications and finite evidence for the stated proposition."
tags: []
sources: []
created: 2026-10-30T01:34:00Z
updated: 2026-10-30T01:34:00Z
---

# The last profile minimum can decrease at shift index one — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/profile_sections/conventions|the complete profile conventions]].

Let O be the retained complete rank-sixteen basis at t=1, N the
rank-twenty-five basis at t=2, and G the rows O together with Y O.
Complete integer-kernel reconstruction and unimodular HNF give
HNF(G)=HNF(N), including every boundary equation. The retained integer
matrix C satisfies C G=N. Thus the shift index is exactly one.

Let Delta_1^2=det(O O^T). The exact comparisons are

    Delta_1^2>(17*2^28)^16,
    max_(row in N) H(row)=8257<2^14.

If sixteen independent lattice vectors all had H<=2^14, each Euclidean
norm would be at most sqrt(17)*2^14. Their sublattice covolume is at
least that of the complete lattice. Hadamard would contradict the first
comparison. Hence the old last minimum exceeds 2^14, while the new
explicit basis bounds the new last minimum below it.

This refutes the explanation that decreases require a nonunit saturation
index. Integral combinations of old rows and their shifts can already
lower the last minimum. It does not refute monotonicity after the last
rational shifted generator has entered: then old rows and their shifts
span the next space, with the same individual heights.
