---
name: theory/models_computation/burst_compression/L11428_parity_character_transference
title: "Parity-character transference"
desc: "A norm-product bound for one specified lattice parity class."
tags: []
sources: []
id: "L11428"
statement: "Let Lambda be a full-rank lattice in a d-dimensional Euclidean space, d>=1, and phi:Lambda->Z/2 a nonzero homomorphism. Let r be the least norm of a vector with phi=1 and delta the least norm in the dual coset representing phi/2 modulo Z. Then 1/2 <= r*delta <= (log(2)/pi)*sqrt((d+2)(d+4)) < d."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-29T03:00:00Z"
updated: 2026-10-29T03:01:43Z
---

# Parity-character transference

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L11428_parity_character_transference/_proof|_proof]]: A Gaussian Poisson-summation argument for one specified parity class.

***

**Statement.** Let Lambda be a full-rank lattice in a d-dimensional Euclidean space, d>=1, and phi:Lambda->Z/2 a nonzero homomorphism. Let r be the least norm of a vector with phi=1 and delta the least norm in the dual coset representing phi/2 modulo Z. Then 1/2 <= r*delta <= (log(2)/pi)*sqrt((d+2)(d+4)) < d.

**Verification.** Author-recorded, tier 0; the [[theory/models_computation/burst_compression/L11428_parity_character_transference/_proof|Gaussian proof retains the specified dual coset]]. No independent examination or formal verification is claimed.

**Use.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/rectangular_forms/refinements/terminal_lifts/polynomial_subspaces/integral_graphs/degree_and_folding/parity_cosets/_index|The polynomial application retains the complete specialization cost and leaves the cofinal bound open]]. The finite examples there test the application, not the general theorem.

## Roadmap

The general lattice inequality is proved at author standing. The remaining arithmetic question is [[theory/models_computation/burst_compression/L11429_cofinal_parity_coset_bound/_index|the cofinal bound for the actual polynomial parity coset]].
