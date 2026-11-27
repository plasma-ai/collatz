---
name: theory/models_computation/source_elimination/L13048_selected_pair_scale_bound
title: "A scale bound for numerical mergers of the selected pair"
desc: "Below half the original exponential parameter, a merger of the selected giant pair must match affine coefficients and constants, even when independent clocks are allowed."
tags: []
sources: []
id: "L13048"
statement: "For a positive integer t let Delta=243*2^3940*t and v=3^2479*(3^Delta-1)/2^3942. If two native shortcut 3x+1 words F,G of lengths r,s satisfy F(1+v)=G(1+6561*v), with max(r,s)<=Delta/2, then r=s, the odd count of F exceeds that of G by 8, and F(1+z)=G(1+6561*z) identically as affine functions of z. Equivalently, any non-affine numerical merger of this selected pair has max(r,s)>Delta/2."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T01:15:49Z"
updated: 2026-10-30T01:27:00Z
---

# A scale bound for numerical mergers of the selected pair

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13048_selected_pair_scale_bound/_proof|_proof]]: Below half the original exponential parameter, a merger of the selected giant pair must match affine coefficients and constants, even when independent clocks are allowed.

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
