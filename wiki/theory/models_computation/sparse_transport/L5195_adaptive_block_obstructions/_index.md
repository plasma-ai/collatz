---
name: theory/models_computation/sparse_transport/L5195_adaptive_block_obstructions
title: "L5195: Actual-source obstructions to short block suppliers"
desc: "Compatible source families refute one-block contraction and constant-error odd budgets; an exact original remains unpaid through three blocks."
tags: []
sources: []
id: "L5195"
statement: "On the actual p=q=1,K=4,e=1 source progression of L5190, a constructed infinite family has bitlength(T^bitlength(x)(x))=log2(3) J+O(1) while bitlength(x)=J+O(1), refuting one-block proportional loss. The specified J=4096,lift=1 original has no original-rank drop throughout its prefix and first three bitlength blocks; its first drop is at literal clock 16247 and quotient clock 2990. A second compatible infinite family has two odd-run lengths J,t-1, only one intervening even step and two complete even tails of length one, with J+t-1-log2(R) unbounded and no original payment. Hence A<=log2(R)+theta E+C fails on these unpaid windows for every fixed finite theta,C. No longer-block or positive-proportional-slack bound is refuted."
status: "proved"
tier: 0
depends_on: ["L5190", "L5194"]
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T10:39:05Z
---

# L5195: Actual-source obstructions to short block suppliers

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5195_adaptive_block_obstructions/_proof|_proof]]: Compatible source families refute one-block contraction and constant-error odd budgets; an exact original remains unpaid through three blocks.

***

On the actual p=q=1,K=4,e=1 source progression of L5190, a constructed infinite family has bitlength(T^bitlength(x)(x))=log2(3) J+O(1) while bitlength(x)=J+O(1), refuting one-block proportional loss. The specified J=4096,lift=1 original has no original-rank drop throughout its prefix and first three bitlength blocks; its first drop is at literal clock 16247 and quotient clock 2990. A second compatible infinite family has two odd-run lengths J,t-1, only one intervening even step and two complete even tails of length one, with J+t-1-log2(R) unbounded and no original payment. Hence A<=log2(R)+theta E+C fails on these unpaid windows for every fixed finite theta,C. No longer-block or positive-proportional-slack bound is refuted.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5190_shadow_to_climb_transport/_index|L5190 supplies the original class and no-descent prefix]]; [[theory/models_computation/sparse_transport/L5194_exact_tail_payment/_index|L5194 supplies the exact normalization and affine rank]].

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
