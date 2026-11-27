---
name: theory/models_computation/burst_compression/L9974_cumulative_degree_partial_height
title: "Cumulative degree pays finitely many field directions"
desc: "The cumulative row degree bounds minimal indices and pays any fixed number of actual integral field directions."
tags: []
sources: []
id: L9974
statement: |
  For the full binary-word polynomial kernel G at M=8n and width 2n, let Sigma=sum_i max_k Phi(i-k), and let mu_0<=...<=mu_n be its reduced-basis degrees. Then Sigma<=(7n^3-n)/6, dim K_D>=(n+1)(D+1)-Sigma, and mu_j<=floor(Sigma/(n+1-j)). For fixed r and delta>0, all sufficiently large n admit r integral function-field independent rows of degree at most floor(Sigma/(n+2-r))+ceil(delta n^2) and log2 product of coefficient heights O(n log n/delta), uniformly in the word. No original-image transversality is asserted.
status: proved
tier: 0
depends_on: [L9944]
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:22:16Z
---

# Cumulative degree pays finitely many field directions

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9974_cumulative_degree_partial_height/_proof|_proof]]: Exact author argument, with its mathematical scope and controls.

***

The [argument](_proof.md) uses
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed word, exact coefficient body, and original-pair conventions]].
The statement is author-recorded at tier 0. No independent review or whole-pillar
conclusion is asserted. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/evidence/_index|The executable evidence]]
checks its finite instances and controls, not the infinite argument.

**Dependency roles.** [[theory/models_computation/burst_compression/L9944_surplus_degree_product_height/_index|L9944 supplies the saturated-kernel covolume and weighted-minima argument]].

## Roadmap

The stated proposition is closed at its recorded scope.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/_index|The source-exclusion sketch]] keeps the stronger uniform
integral-height and original-image obligations explicit.
