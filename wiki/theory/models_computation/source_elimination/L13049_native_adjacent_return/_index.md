---
name: theory/models_computation/source_elimination/L13049_native_adjacent_return
title: "An unbounded adjacent return and its exact price"
desc: "A native burst returns an adjacent pair, with an explicit guarded contraction and an infinite family on which the maximal immediate contraction still exceeds the unchanged entry."
tags: []
sources: []
id: "L13049"
statement: "Let h>=1 and u be a positive odd integer with 3^(h-1)*u=25 modulo 32, and set x=2^h*u-2 and R=(3^(h+1)*u-1)/32. Native words E O^(h-1) E^3 O^2 and O^h E O E^3 send x,x+1 to R+1,R; this is their first positive equal-odd-count clock, h+5. For s=floor(v2(R-1)/2), the maximal consecutive adjacent OE/EO contractions have minimum M_s=1+3^s*(R-1)/4^s, with 2^(2s+5)*(M_s-x)=(3^(h+s+1)-2^(h+2s+5))*u+3*2^(2s+5)-33*3^s. If h>=3, j>=0, 2*3^(h+j+1)<=2^(h+2j+5), and 3^(h+1)*u=33 modulo 2^(2j+5), then at least j contractions are native and M_j<x. For h=192k+7,u=1,k>=0 the maximal contraction has s=1 and M_1>x."
status: "proved"
tier: 0
depends_on: []
created: "2026-10-30T01:15:49Z"
updated: 2026-10-30T01:27:00Z
---

# An unbounded adjacent return and its exact price

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L13049_native_adjacent_return/_proof|_proof]]: A native burst returns an adjacent pair, with an explicit guarded contraction and an infinite family on which the maximal immediate contraction still exceeds the unchanged entry.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
verification, strict-keystone classification or conjecture solution is claimed.

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/_index|The guarded-merger research sketch explains the exact role and remaining universal acquisition gap]].

## How to verify

From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/evidence/main.py --group returns
```

[[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/evidence/_index|The evidence owner states the full inputs, finite reductions, arithmetic and failure behavior]].
Each unbounded conclusion uses the written proof, not extrapolation from
sampled values.

## Roadmap

The stated proposition is complete at author standing. Universal native
original-price acquisition remains open on the linked research sketch.
