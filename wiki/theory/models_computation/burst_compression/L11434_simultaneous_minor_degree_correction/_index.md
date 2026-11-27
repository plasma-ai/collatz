---
name: theory/models_computation/burst_compression/L11434_simultaneous_minor_degree_correction
title: Simultaneous minor degree and divisor certificates
desc: Assignment weights and exact series orders certify common determinant degree losses and
  integral factors.
tags: []
sources: []
id: L11434
statement: Let A_ik(Y)=Y^U_ik for nonnegative integer exponents U in an n by m matrix. If integer
  weights alpha_i,beta_k satisfy beta_k>=0 and alpha_i+beta_k>=U_ik, and every n-minor of C(T)_ik=T^(alpha_i+beta_k-U_ik)
  has order at least delta at zero, then every n-minor of A has degree at most sum alpha_i+sum
  beta_k-delta. The common order can be certified by exact truncated power-series elimination
  with explicit remaining precision. If rank A(-1)=n-a, every n-minor also has an integral quotient
  by (Y+1)^a. These certificates justify lowering complete scalar-lift degrees and dividing their
  scalars by the corresponding powers of s and s+8 at q=8/s.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T11:17:03Z'
updated: 2026-10-29T11:24:46Z
---

# Simultaneous minor degree and divisor certificates

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11434_simultaneous_minor_degree_correction/_proof|_proof]]: The complete argument, its exact finite inputs where needed, and its scope.

***

Let A_ik(Y)=Y^U_ik for nonnegative integer exponents U in an n by m matrix. If integer weights alpha_i,beta_k satisfy beta_k>=0 and alpha_i+beta_k>=U_ik, and every n-minor of C(T)_ik=T^(alpha_i+beta_k-U_ik) has order at least delta at zero, then every n-minor of A has degree at most sum alpha_i+sum beta_k-delta. The common order can be certified by exact truncated power-series elimination with explicit remaining precision. If rank A(-1)=n-a, every n-minor also has an integral quotient by (Y+1)^a. These certificates justify lowering complete scalar-lift degrees and dividing their scalars by the corresponding powers of s and s+8 at q=8/s.

**Current verification record.** Author-recorded, tier 0. The [[theory/models_computation/burst_compression/L11434_simultaneous_minor_degree_correction/_proof|proof]] and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/evidence/_index|exact finite evidence]] retain the stated costs and scope. No independent or formal verification is claimed.

## Roadmap

The stated certificates are closed at author standing. Their size does not bound the selected odd vector; [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evaluated_images/scalar_gluing/remaining_gap|the remaining arithmetic price]] is separate.
