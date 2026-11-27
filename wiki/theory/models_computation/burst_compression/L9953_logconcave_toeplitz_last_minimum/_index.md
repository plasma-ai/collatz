---
name: theory/models_computation/burst_compression/L9953_logconcave_toeplitz_last_minimum
title: "Positive log-concave Toeplitz kernels can have a large last minimum"
desc: "An exact two-row Toeplitz family has last kernel minimum K^3(K-1)+1 despite entry height K^3."
tags: []
sources: []
id: L9953
statement: |
  For each integer K>=2, let A_K have rows (K^3,K^3,K^2,K,1) and (K^3-1,K^3,K^3,K^2,K). Its positive Toeplitz sequence is log-concave and its largest entry is H_A=K^3. The third successive minimum in the infinity norm of ker_Z A_K is exactly K^3(K-1)+1. Therefore no bound lambda_3<=C H_A with C independent of K follows from positivity, Toeplitz structure and log-concavity alone. This family is not the prescribed two-prime binary-ramp matrix.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T17:00:00Z
updated: 2026-10-28T17:29:40Z
---

# Positive log-concave Toeplitz kernels can have a large last minimum

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9953_logconcave_toeplitz_last_minimum/_proof|_proof]]: A primitive relation between the first two coordinates forces the expensive independent direction.

***

The [elementary proof](_proof.md) isolates the arithmetic obstruction to
a generic replacement for the
[[theory/models_computation/burst_compression/L9954_cofinal_two_prime_last_minimum/_index|open two-prime last-minimum supplier]].
The dimension is fixed; the ratio to the entry height is unbounded.

**Current verification record.** Author-recorded proof, tier 0. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/integral_selection/evidence/_index|the exact finite evidence and its rerun command]]
checks the explicit identities on finite examples; the all-$K$ proof is
algebraic.

## Roadmap

The counterexample family is complete. A bound using the prescribed powers
of eight and nine and the binary exponent increments remains open.
