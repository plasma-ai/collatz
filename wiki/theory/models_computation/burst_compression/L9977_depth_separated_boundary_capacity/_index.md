---
name: theory/models_computation/burst_compression/L9977_depth_separated_boundary_capacity
title: "A depth gap and cheap shift capacity force two boundary directions"
desc: "A depth gap and enough shifted cheap rows force polynomial boundary rank two, without a germ bound."
tags: []
sources: []
id: L9977
statement: |
  Let G and G′ be the full original and depth-two polynomial kernels, with beta(R)=(R_0,sum_{k>=1}R_k Y^Phi(n+1-k)) and ker beta=SG′. Let nu be the minimum nonzero degree in G′, B_n=max_{1<=k<=2n}Phi(n+1-k), and let independent rows R_i in G have degrees d_i<=d<nu. Put C=sum_i(d-d_i+1). If C>d+B_n+1, or if C>d+1 and some first coordinate R_i,0 is nonzero, then their beta images have function-field rank two. This is not a bound on the determinant valuation at 8/9.
status: proved
tier: 0
depends_on: [L9966]
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:22:16Z
---

# A depth gap and cheap shift capacity force two boundary directions

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9977_depth_separated_boundary_capacity/_proof|_proof]]: Exact author argument, with its mathematical scope and controls.

***

The [argument](_proof.md) uses
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed word, exact coefficient body, and original-pair conventions]].
The statement is author-recorded at tier 0. No independent review or whole-pillar
conclusion is asserted. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/evidence/_index|The executable evidence]]
checks its finite instances and controls, not the infinite argument.

**Dependency roles.** [[theory/models_computation/burst_compression/L9966_integral_boundary_germ_certificate/_index|L9966 supplies the boundary map and its depth-two kernel]].

## Roadmap

The stated proposition is closed at its recorded scope.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/_index|The source-exclusion sketch]] keeps the stronger uniform
integral-height and original-image obligations explicit.
