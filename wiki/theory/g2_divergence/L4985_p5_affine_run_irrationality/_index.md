---
name: theory/g2_divergence/L4985_p5_affine_run_irrationality
title: 'Irrational seeds for affine P5 run lengths'
desc: |
  Explicit Gaussian Padé forms give a nonzero two-adic remainder and a quadratic height surplus.
tags: []
sources: []
id: L4985
statement: |
  For integers a>=1 and b>=-a, put A=8/9, B=16/27, q=A^a and
  t=B*A^(2a+b). The two-adic value F_q(t)=sum_(k>=0)q^(k(k-1)/2)*t^k
  is irrational over Q. The depth word product_(j>=1)(2^(a*j+b)3) has
  unique normalized two-adic seed u=A^(a+b)*F_q(t)/27, where
  u=(z+4)/36. Hence neither this word nor any finite prefix followed by
  this word has a rational seed, and in particular neither is realized
  by one positive ordinary P5 source. This excludes only the stated family,
  not every P5 word or unrestricted bounded-depth pd returns.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:59:24Z
---

# Irrational seeds for affine P5 run lengths

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4985_p5_affine_run_irrationality/_proof|_proof]]: The exact carry dictionary and Gaussian coefficient identity give a nonzero integer norm contradiction.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted. The [proof](_proof.md) establishes only the stated scope.

## Roadmap

The proposition is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/_index|The arithmetic-precision sketch keeps the full P5 count and fixed-source H2 supplier separate from these scoped results]].

**How to verify.** Read the argument and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/evidence/_index|the deterministic exact checks at their declared finite scope]].
