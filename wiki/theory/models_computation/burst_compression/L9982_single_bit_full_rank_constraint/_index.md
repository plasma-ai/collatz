---
name: theory/models_computation/burst_compression/L9982_single_bit_full_rank_constraint
title: "One binary increment changes n independent local constraints"
desc: "A single changed binary increment has full row-rank effect and leaves only one common kernel direction."
tags: []
sources: []
id: L9982
statement: |
  At M=8n,d=2n, compare the full zero-word matrix T_0 with T_1 obtained by changing only epsilon_M to one. Then T_1-T_0 has rank n over Q(Y) and at q=8/9, and ker T_0 intersect ker T_1 has dimension one at both fields. Hence one exceptional bit does not in general cost only one quotient equation, and the new full kernel cannot be recovered while staying in the old kernel span.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:22:16Z
---

# One binary increment changes n independent local constraints

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9982_single_bit_full_rank_constraint/_proof|_proof]]: Exact author argument, with its mathematical scope and controls.

***

The [argument](_proof.md) uses
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed word, exact coefficient body, and original-pair conventions]].
The statement is author-recorded at tier 0. No independent review or whole-pillar
conclusion is asserted. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/evidence/_index|The executable evidence]]
checks its finite instances and controls, not the infinite argument.

## Roadmap

The stated proposition is closed at its recorded scope.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/_index|The source-exclusion sketch]] keeps the stronger uniform
integral-height and original-image obligations explicit.
