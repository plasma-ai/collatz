---
name: theory/models_computation/L9495_irreducible_weighted_track_obstruction
title: "Irreducible weighted tracks cannot pay the unit edges"
desc: "Finite-state log-cost extrema handle correlated incoming states without a projective ratio bound."
tags: []
sources: []
id: "L9495"
statement: "In any radix b=2^a*3^c with integers a,c>=1, no canonical LSB-first nonnegative integer matrix readout h satisfies h(n)-h(T(n))>=n mod 2 for all n>1 not divisible by 3 if each digit matrix has exactly one positive entry in each column and the union graph of its deterministic column transitions is strongly connected. Zero rows and noninjective transitions are permitted. T is the halted shortcut 3n+1 map."
status: "proved"
tier: 0
depends_on: ["L9491", "L9494"]
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T14:43:32Z
---

# Irreducible weighted tracks cannot pay the unit edges

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9495_irreducible_weighted_track_obstruction/_proof|_proof]]: A strongly connected finite-state mean contradicts the literal odd-chain length gain.

***

**Statement.** In any radix b=2^a*3^c with integers a,c>=1, no canonical LSB-first nonnegative integer matrix readout h satisfies h(n)-h(T(n))>=n mod 2 for all n>1 not divisible by 3 if each digit matrix has exactly one positive entry in each column and the union graph of its deterministic column transitions is strongly connected. Zero rows and noninjective transitions are permitted. T is the halted shortcut 3n+1 map.

**Standing.** Author-recorded, tier 0. No independent adversarial review or formal verification is claimed.

The [proof](_proof.md) treats positive and zero stationary mean separately.

**Dependency roles.** [[theory/models_computation/L9491_mixed_radix_additive_obstruction/_index|L9491]] provides the finite-state Poisson framework; the needed martingale estimate is also restated. [[theory/models_computation/L9494_positive_word_product_obstruction/_index|L9494]] provides the literal affine-window transfer, not its positive-product hypothesis.

## Roadmap

The stated result is closed at author standing; its explicitly excluded extensions remain open.

[The coupled register construction](../../../research/models_computation/base_six_costs/registers.md) explains which payment and cone obligations remain toward convergence.
