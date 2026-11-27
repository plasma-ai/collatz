---
name: theory/models_computation/source_elimination/L13051_virtual_power_bank_separation
title: "Virtual separation of the affordable power bank"
desc: "Every integer power index up to 526 has a native virtual path avoiding the negative source fixed point; the proof includes all lower indices by an invariant interval."
tags: []
sources: []
id: "L13051"
statement: "Let R=1-2^3942/3^2478 and define T on rationals with odd reduced denominator by T(x)=x/2 when the reduced numerator is even and T(x)=(3x+1)/2 when it is odd. For every integer k<=526 and every j>=0, T^j(3^k*R-1) is neither -2 nor -1. Consequently no affine merger identity native at this virtual guard can join the source path from -2 to one of these power-anchor paths. This is a virtual guard statement, not nonpayment of a positive source by the full original bank."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T01:15:49Z"
updated: 2026-10-30T01:27:00Z
---

# Virtual separation of the affordable power bank

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13051_virtual_power_bank_separation/_proof|_proof]]: Every integer power index up to 526 has a native virtual path avoiding the negative source fixed point; the proof includes all lower indices by an invariant interval.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strict-keystone classification or conjecture solution is claimed.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/_index|The guarded-merger research sketch explains the exact role and remaining universal acquisition gap]].

## How to verify

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/evidence/main.py --group powers
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/evidence/_index|The evidence owner states the full inputs, finite reductions, arithmetic and failure behavior]].
Each unbounded conclusion uses the written proof, not extrapolation from
sampled values.

## Roadmap

The stated proposition is complete at author standing. Universal native
original-price acquisition remains open on the linked research sketch.
