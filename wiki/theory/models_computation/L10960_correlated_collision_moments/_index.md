---
name: theory/models_computation/L10960_correlated_collision_moments
title: "Exact correlated collision moments"
desc: "Two fully guarded division products have exact negative mean drift for specified quadratic readers."
tags: []
sources: []
id: "L10960"
statement: "For the two canonical collision families and readers defined in the proof, restrict y to 13 modulo 27 and put n=(8y-5)/9. Then n is one positive odd unit and S(S(n))=y with valuations 1,2. For the scattered #01 reader and blocks 0110,1001 with collars 11,1, the conditional mean f(n)-f(y) is 1-11*t/6+O(t^11/2^t). For the specified twelve-state C2 x C2 reader and blocks 0011110001101001,0011110010100101 with the same collars, it is -t/2-689/30+o(1). Exact integer transfer matrices and rational spectral projections prove these asymptotics. No universal collision-drift or pointwise sign assertion follows."
status: "proved"
tier: 0
depends_on: ["L10957"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Exact correlated collision moments

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10960_correlated_collision_moments/_proof|_proof]]: Argument, imported premises, and exact scope.

[[theory/models_computation/L10960_correlated_collision_moments/evidence/_index|evidence/]]: Finite domains, exact arithmetic and replay limits.

***

**Dependency role.** [[theory/models_computation/L10957_payer_polynomial_degree_transfer/_index|L10957 supplies the concrete twelve-state reader and explains payer-conditioned full-degree collisions]]. The finite moment computations below are independently reproducible from their displayed definitions and do not assume that either reader pays.

The distinction between a negative conditional mean and a pointwise statement is essential: the first family has positive individual drops even where its mean is negative.

**Standing.** Author-recorded, tier 0. No independent adversarial examination
or formal verification has been completed. Finite checks certify only their
stated finite subjects; the infinite conclusions rest on the proof and its
explicit premises.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/correlated_arithmetic_readouts|whole-integer construction sketch]]
keeps the all-source payer and complete paying-cone obligations open.
The [proof](_proof.md) gives the argument; the
[evidence page](evidence/_index.md) gives the exact replay and its limits.
