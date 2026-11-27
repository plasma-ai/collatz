---
name: theory/models_computation/burst_compression/L4492_six_paid_kernel_directions
title: "Six uniformly paid integer kernel directions"
desc: "Degree slack, coefficient-cube fibers and primitive exterior specialization produce six independent directions with all arithmetic costs retained."
tags: []
sources: []
id: L4492
statement: |
  For every integer n>=400 and every binary word on [16n,19n), let
  M=18n, q=8/9, u_h=h(h-1)/2+C_(M+h)-C_M for compatible prefix sums C,
  A_ik=q^u_(i-k), 1<=i<=n, 0<=k<=2n, and Lambda=ker A intersect Z^(2n+1).
  There is a six-dimensional rational subspace V of ker A such that
  Gamma=V intersect Z^(2n+1) has an integer basis r_1,...,r_6 satisfying
  max_j ||r_j||_infinity <= R_n=9^(n^2+1)*2^(16n^2).
  In particular the sixth sup-norm successive minimum of Lambda is at most R_n.
  No assertion of source-pair rank two or of a specified odd class is included.
status: proved
tier: 0
depends_on: ["L4476"]
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T12:22:50Z
---

# Six uniformly paid integer kernel directions

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L4492_six_paid_kernel_directions/_proof|_proof]]: A counting proof separates function-field directions and an explicit factor price makes their arithmetic specialization affordable.

***

**Statement.** For every integer n>=400 and every binary word on [16n,19n), let M=18n, q=8/9, u_h=h(h-1)/2+C_(M+h)-C_M for compatible prefix sums C, A_ik=q^u_(i-k), 1<=i<=n, 0<=k<=2n, and Lambda=ker A intersect Z^(2n+1). There is a six-dimensional rational subspace V of ker A such that Gamma=V intersect Z^(2n+1) has an integer basis r_1,...,r_6 satisfying max_j ||r_j||_infinity <= R_n=9^(n^2+1)*2^(16n^2). In particular the sixth sup-norm successive minimum of Lambda is at most R_n. No assertion of source-pair rank two or of a specified odd class is included.

**Current verification record.** Author-recorded, tier 0. The argument and its exact finite inputs have author checks only; no independent review or formal verification is claimed.

[The complete proof](_proof.md) supplies six function-field directions, divides their common exterior factor with an explicit Mahler price, and clears the entire specialization denominator before joint saturation.

**Dependency role.** [[theory/models_computation/burst_compression/L4476_short_polynomial_relation/_index|L4476 supplies the full row rank and filtered kernel dimension bound]]. The proof does not assume a quadratic last minimal index or a small complete polynomial basis.

**Evidence.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/evidence/_index|Exact finite inputs]] test specialization rank loss, gcd division, all coordinate denominators, saturation and the price constants. They do not replace the uniform proof.

## Roadmap

The six-direction theorem is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/selection|The remaining source selector]] asks for a paid subspace with a nonzero weighted tail or two independent evaluated pairs cofinally for the same fixed word. Six kernel directions alone do not give either condition. The original L528 implication still has separate extraction and schedule-coverage gaps.
