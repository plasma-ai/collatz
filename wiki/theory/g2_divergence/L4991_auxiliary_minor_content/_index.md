---
name: theory/g2_divergence/L4991_auxiliary_minor_content
title: 'Three-adic content of auxiliary kernel rows'
desc: |
  An antitone convex assignment gives a uniform minor divisor and a covolume bound, without a last-minimum bound.
tags: []
sources: []
id: L4991
statement: |
  For every binary perturbation and even n>=4, let ell=n/2 and use the
  matrix A, exponents E_ij and row maxima hi_i of L4990, i=1,...,ell.
  Let G be the gcd of all ell-column minors of A. For 0<=k<=ell set
  j_i(k)=n+1-i for i<=k and j_i(k)=ell-i for i>k; put
  M=max_k sum_i E_(i,j_i(k)) and R3=2(sum_i hi_i-M).
  Then 3^R3 divides G, uniformly R3=(7/64)n^3+O(n^2), and the
  Euclidean covolume of K=ker_Z A satisfies
  log2 covol(K)<=(35log2(3)/192)n^3+O(n^2+nlog n).
  Equality in the divisibility valuation is not asserted. This volume
  estimate does not assert a bound for the last successive minimum.
status: proved
tier: 0
depends_on: [L4990]
created: 2026-10-28T05:10:00Z
updated: 2026-10-28T05:16:25Z
---

# Three-adic content of auxiliary kernel rows

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4991_auxiliary_minor_content/_proof|_proof]]: Convexity and the antitone assignment reduce all determinant terms to finitely many edge assignments.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted.

**Dependency role.** [[theory/g2_divergence/L4990_auxiliary_kernel_rank_escape/_index|L4990 defines the full-rank auxiliary matrix and saturated kernel]]. The [proof](_proof.md) gives the divisor and volume calculation.

## Roadmap

The stated divisor and covolume bound are complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/_index|The kernel-geometry sketch explains why the uniform height estimate remains open]].

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/kernel_geometry/evidence/_index|the exact assignment, minor and saturation checks]].
