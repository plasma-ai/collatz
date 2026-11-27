---
name: theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget
title: "L5196: Arithmetic budgets for a fixed number of actual bursts"
desc: "The rational Subspace Theorem bounds fixed-run odd counts, with arbitrary even tails and an explicit treatment of exceptional subspaces."
tags: []
sources: []
id: "L5196"
statement: "For the shortcut 3x+1 map, let n_i be successive odd endpoints, n_i+1=2^{k_i}v_i with v_i odd, and e_i=v2(3^{k_i}v_i-1). For every epsilon>0 there is C_epsilon such that k_0+e_0+k_1 <= (1+epsilon) log2(n_0+1)+C_epsilon. For every fixed r>=1 there is C_{r,epsilon} such that sum_{i<r} k_i <= (1+epsilon) log2(n_0+1)+C_{r,epsilon}, uniformly in positive odd n_0, without bounding the e_i. The constants are ineffective. For each fixed orbit H_t=log2(n_t+1) satisfies log(H_t)/t -> 0. On a fixed actual progression with boundary x affine and positive in the original rank R, the number of bursts through two bitlength blocks tends to infinity along sources having no original-rank drop. No quantitative rate in r or convergence assertion follows."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T10:39:05Z
---

# L5196: Arithmetic budgets for a fixed number of actual bursts

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5196_fixed_burst_arithmetic_budget/_proof|_proof]]: The rational Subspace Theorem bounds fixed-run odd counts, with arbitrary even tails and an explicit treatment of exceptional subspaces.

***

For the shortcut 3x+1 map, let n_i be successive odd endpoints, n_i+1=2^{k_i}v_i with v_i odd, and e_i=v2(3^{k_i}v_i-1). For every epsilon>0 there is C_epsilon such that k_0+e_0+k_1 <= (1+epsilon) log2(n_0+1)+C_epsilon. For every fixed r>=1 there is C_{r,epsilon} such that sum_{i<r} k_i <= (1+epsilon) log2(n_0+1)+C_{r,epsilon}, uniformly in positive odd n_0, without bounding the e_i. The constants are ineffective. For each fixed orbit H_t=log2(n_t+1) satisfies log(H_t)/t -> 0. On a fixed actual progression with boundary x affine and positive in the original rank R, the number of bursts through two bitlength blocks tends to infinity along sources having no original-rank drop. No quantitative rate in r or convergence assertion follows.

**External premise.** The proof imports the published [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|fixed-dimensional finite-place rational Subspace Theorem]] and supplies its actual forms and exceptional-subspace analysis.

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
