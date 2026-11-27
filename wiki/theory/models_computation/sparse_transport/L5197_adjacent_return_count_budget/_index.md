---
name: theory/models_computation/sparse_transport/L5197_adjacent_return_count_budget
title: "L5197: Adjacent coupled return counts share an arithmetic budget"
desc: "Actual binary and ternary valuations constrain consecutive D/P counts through a fixed two-dimensional Subspace Theorem estimate."
tags: []
sources: []
id: "L5197"
statement: "At successive odd integer D-inputs u_i=(z_i+61)/4 of the L5184 grammar, with previous count p and current count q, v3(u_i)=7p, v2(6561u_i+152597)=11q+14, and u_{i+1}=3^(7q)(6561u_i+152597)/2^(11q+14). For every epsilon>0, 3^(7p)2^(11q+14)<=C_epsilon u_i^(1+epsilon), with an ineffective constant. Writing H_i=log2(u_i) and gamma=7log2(3)/11 gives H_{i+1}<=gamma H_{i-1}+(gamma-1)epsilon H_i+O_epsilon(1). This permits growth and supplies neither descent nor exit coverage."
status: "proved"
tier: 0
depends_on: ["L5184"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T10:39:05Z
---

# L5197: Adjacent coupled return counts share an arithmetic budget

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5197_adjacent_return_count_budget/_proof|_proof]]: Actual binary and ternary valuations constrain consecutive D/P counts through a fixed two-dimensional Subspace Theorem estimate.

***

At successive odd integer D-inputs u_i=(z_i+61)/4 of the L5184 grammar, with previous count p and current count q, v3(u_i)=7p, v2(6561u_i+152597)=11q+14, and u_{i+1}=3^(7q)(6561u_i+152597)/2^(11q+14). For every epsilon>0, 3^(7p)2^(11q+14)<=C_epsilon u_i^(1+epsilon), with an ineffective constant. Writing H_i=log2(u_i) and gamma=7log2(3)/11 gives H_{i+1}<=gamma H_{i-1}+(gamma-1)epsilon H_i+O_epsilon(1). This permits growth and supplies neither descent nor exit coverage.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5184_mixed_translation_returns/_index|L5184 supplies the literal grammar and recurrence]]. The proof imports the [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]] only in dimension two.

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent review
or formal verification is claimed. The exact arithmetic checks in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/_index|the source and phase evidence]] test the stated
identities, witnesses and control cases; they do not verify an ineffective
asymptotic theorem by enumeration. Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/phases/main.py
```

## Roadmap

The stated result is complete at author standing. Its role and remaining
limits are set out in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/phase_transport|the source-preserving
phase transport sketch]]. The global positive occupation estimate remains open.
