---
name: theory/models_computation/burst_compression/L9967_quantitative_origin_recovery
title: "Degree-preserving integral origin recovery with a product-height bound"
desc: "Truncated cofactors restore full origin rank without a degree increase and with an explicit product-height bound."
tags: []
sources: []
id: L9967
statement: |
  Let r=n+1 and let R be r independent rows over Q(Y) in the full integral polynomial kernel T, all of degree at most D, with coefficient infinity heights H_1,...,H_r at least one. There exist r integral rows in the same full kernel, of degree at most D and coefficient height at most r!(D+1)^(r-1) product H_i, whose constant vectors have rank r. This does not assert retention of a proper selected coefficient module, independence modulo two, or increased rank at 8/9. Conditional on L9944's quadratic degree surplus, the recovered coefficient heights have logarithm O(n log n).
status: proved
tier: 0
depends_on: [L9944]
created: 2026-10-29T01:00:00Z
updated: 2026-10-29T01:42:11Z
---

# Degree-preserving integral origin recovery with a product-height bound

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9967_quantitative_origin_recovery/_proof|_proof]]: Exact argument, controls, and scope of the stated proposition.

***

The statement uses [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/conventions|the fixed-word conventions and complete original prices]] where applicable. The [proof](_proof.md)
records the complete author argument. Its standing is tier 0; no independent
verification or whole-target conclusion is asserted. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/evidence/_index|the exact executable witnesses]] checks the
finite instances and exact arithmetic described there.

## Roadmap

The stated proposition is closed at its recorded scope. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/boundary_lifts/_index|the two-direction construction and remaining gaps]] identifies the stronger open construction.
