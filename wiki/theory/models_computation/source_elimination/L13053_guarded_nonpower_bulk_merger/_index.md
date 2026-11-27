---
name: theory/models_computation/source_elimination/L13053_guarded_nonpower_bulk_merger
title: "A guarded nonpower original with a long bulk merger"
desc: "A full ternary parameter class has a cheaper nonpower original meeting at source clock 10; the class admits every finite binary-shadow delay."
tags: []
sources: []
id: "L13053"
statement: "For every positive t=16469 modulo 19683, put Delta=243*2^3940*t, N=527+Delta, n=(512*2^N-1129)/729 and q=(2^(N+23)-29697163)/3^15. Then q,n are positive odd integers, q<n, and T^24(q)=T^10(n)=3*2^(N-1)-1 under shortcut 3x+1. The maximal initial odd burst of q has length 5 and cofactor (2^(N+18)-479633)/3^15=5 modulo 8, so it is not a power of 3. This ternary guard is necessary and sufficient for this fixed donor word. For every h>=0 it contains positive t with v2(3^2479*(3^Delta-1)/2^3942+3)=h."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T04:28:42Z"
updated: 2026-10-30T04:31:44Z
---

# A guarded nonpower original with a long bulk merger

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13053_guarded_nonpower_bulk_merger/_proof|_proof]]: A full ternary parameter class has a cheaper nonpower original meeting at source clock 10; the class admits every finite binary-shadow delay.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strictly weaker keystone classification or Collatz solution
is claimed.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/_index|The original-bank research sketch states the role of this result and the remaining pointwise selection gap]].

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/evidence/main.py --group nonpower
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/ordinary_bank_reductions/evidence/_index|The evidence owner states the exact inputs, arithmetic, finite reductions and limits]].
The unbounded conclusions use the written proof, not finite extrapolation.

## Roadmap

The stated proposition is complete at author standing. Universal acquisition
of a native originally cheaper merger remains open on the linked sketch.
