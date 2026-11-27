---
name: theory/models_computation/burst_compression/L11451_separated_native_minor_valuations
title: "Separated native minors have exact extremal valuations"
desc: "For a binary exponent U(t)=binom(t,2)+C_(M+t)-C_M, let A_T have entries (8/9)^U(i-t_j), rows i=1..n, and increasing integer columns t_1<...<t_n whose consecutive gaps are at least two. With s=sum_i U(i-t_i) and a=sum_i U(i-t_(n+1-i)), the determinant is nonzero, v2(det A_T)=3s and v3(det A_T)=-2a. Hence its real absolute value is at least 8^s/9^a. "
tags: []
sources: []
id: L11451
statement: "For a binary exponent U(t)=binom(t,2)+C_(M+t)-C_M, let A_T have entries (8/9)^U(i-t_j), rows i=1..n, and increasing integer columns t_1<...<t_n whose consecutive gaps are at least two. With s=sum_i U(i-t_i) and a=sum_i U(i-t_(n+1-i)), the determinant is nonzero, v2(det A_T)=3s and v3(det A_T)=-2a. Hence its real absolute value is at least 8^s/9^a. In the native cutoff-two rectangle, strictness also makes the two-adic valuation exact for columns (2,3,5,...,2n-1); the analogous three-adic exactness need not hold. For the zero word and alternating columns, a-s=n(n^2-1)/3, so these elementary lower and upper bounds have cubic logarithmic separation."
status: proved
tier: 0
depends_on: ["L11449"]
created: 2026-10-29T15:45:00Z
updated: 2026-10-29T16:02:54Z
---

# Separated native minors have exact extremal valuations

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11451_separated_native_minor_valuations/_proof|_proof]]: Exact argument and limits for separated native minors have exact extremal valuations.

***

For a binary exponent U(t)=binom(t,2)+C_(M+t)-C_M, let A_T have entries (8/9)^U(i-t_j), rows i=1..n, and increasing integer columns t_1<...<t_n whose consecutive gaps are at least two. With s=sum_i U(i-t_i) and a=sum_i U(i-t_(n+1-i)), the determinant is nonzero, v2(det A_T)=3s and v3(det A_T)=-2a. Hence its real absolute value is at least 8^s/9^a. In the native cutoff-two rectangle, strictness also makes the two-adic valuation exact for columns (2,3,5,...,2n-1); the analogous three-adic exactness need not hold. For the zero word and alternating columns, a-s=n(n^2-1)/3, so these elementary lower and upper bounds have cubic logarithmic separation.

Author-recorded, tier 0. The [proof](_proof.md) gives the exact scope. No independent or formal verification is claimed.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/evidence/_index|portable evidence]] checks the retained finite instances and counterexamples. It does not prove a cofinal supplier. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/native_lattice_flags/_index|native lattice route]] explains the mathematical use.

## Roadmap

The stated result is closed at author standing. The cofinal last-minimum estimate and all whole-target acquisition obligations remain open.
