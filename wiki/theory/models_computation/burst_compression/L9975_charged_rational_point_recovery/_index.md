---
name: theory/models_computation/burst_compression/L9975_charged_rational_point_recovery
title: "Degree-preserving rational-point recovery with its denominator paid"
desc: "A truncated adjugate at 8/9 recovers point rank without degree increase, with every Taylor denominator charged."
tags: []
sources: []
id: L9975
statement: |
  Let r>=2 integral polynomial rows R_i be independent over Q(Y), of degree at most D and coefficient heights H_i. Put L=9Y-8, m=(r-1)D and P_*=r!(D+1)^(r-1) product H_i. Choose a nonzero r-column minor of minimum L-order h, and let A be its adjugate. Then G=9^m Taylor_{q,h}(A)R/L^h is integral, has degree at most D and point rank r at q=8/9, and has coefficient height at most 9^m P_*(m+1)(h+1)max(1,2m)^h, with 9^h<=P_*. Combined with L9974, this supplies cofinally paid point rank three in every full binary-word kernel, but not two independent original pairs.
status: proved
tier: 0
depends_on: [L9974]
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:22:16Z
---

# Degree-preserving rational-point recovery with its denominator paid

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9975_charged_rational_point_recovery/_proof|_proof]]: Exact author argument, with its mathematical scope and controls.

***

The [argument](_proof.md) uses
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed word, exact coefficient body, and original-pair conventions]].
The statement is author-recorded at tier 0. No independent review or whole-pillar
conclusion is asserted. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/evidence/_index|The executable evidence]]
checks its finite instances and controls, not the infinite argument.

**Dependency roles.** [[theory/models_computation/burst_compression/L9974_cumulative_degree_partial_height/_index|L9974 supplies the small fixed-r input degree and product height]].

## Roadmap

The stated proposition is closed at its recorded scope.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/_index|The source-exclusion sketch]] keeps the stronger uniform
integral-height and original-image obligations explicit.
