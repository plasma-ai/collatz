---
name: theory/models_computation/source_elimination/L13050_affine_return_incompleteness
title: "Affine-only adjacent-return closure misses ordinary mergers"
desc: "Two positive ordinary pairs merge literally although no pair of native word maps agrees affinely; one also has no smaller equal-slope adjacent return at any clocks."
tags: []
sources: []
id: "L13050"
statement: "For shortcut 3x+1, T^10(7)=T^10(8)=2 and T^68(126)=T^68(127)=2. For each of these pairs, no finite words F,G native at its two inputs satisfy F(x)=G(x+1) identically as affine functions. For the pair 126,127 there are also no such native F,G with F(x)-G(x+1) identically 1 or -1 and min(F(126),G(127))<126. The only positive synchronous equal-slope adjacent returns before its merger have minima 205 at clock 12 and 154 at clock 14."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T01:15:49Z"
updated: 2026-10-30T01:27:00Z
---

# Affine-only adjacent-return closure misses ordinary mergers

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13050_affine_return_incompleteness/_proof|_proof]]: Two positive ordinary pairs merge literally although no pair of native word maps agrees affinely; one also has no smaller equal-slope adjacent return at any clocks.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strict-keystone classification or conjecture solution is claimed.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/_index|The guarded-merger research sketch explains the exact role and remaining universal acquisition gap]].

## How to verify

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/evidence/main.py --group numerical
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/evidence/_index|The evidence owner states the full inputs, finite reductions, arithmetic and failure behavior]].
Each unbounded conclusion uses the written proof, not extrapolation from
sampled values.

## Roadmap

The stated proposition is complete at author standing. Universal native
original-price acquisition remains open on the linked research sketch.
