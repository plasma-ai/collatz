---
name: theory/models_computation/sparse_transport/L5188_injective_shadow_boundary
title: "L5188: Injective transport through a negative-five shadow"
desc: "A complete positive original-family parameterization preserves coupled valuations and both clocks through arbitrarily many quotient bursts."
tags: []
sources: []
id: L5188
statement: "In the L5184 original family, take a DP^p exit z=2^(3q+r)u-5 with p,q>=1, r in {1,2,3} and u positive odd. Writing the full source word as (3^a n+B)/2^L, a=44+7p and L=67+11p, the original condition is exactly u=(B+5*2^L)2^(-(L+3q+r)) modulo 3^(a+1), together with n=(2^L z-B)/3^a>=N0. After q source OOE blocks and companion OE blocks, the boundary is X=2^r3^(2q)u-5, Y=2^(q+r)3^q u+1 at literal clocks L+3q,L-2+2q and Q clocks 19+2p+q,13+2p+q. The map n to pi(X) is injective. Every finite q occurs; the two post-exit Q windows have no common state and the source window stays above its original rank."
status: proved
tier: 0
depends_on: ["L5184"]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T07:59:04Z
---

# L5188: Injective transport through a negative-five shadow

[[theory/models_computation/sparse_transport/_index|..]]

[[theory/models_computation/sparse_transport/L5188_injective_shadow_boundary/_proof|_proof]]: A complete positive original-family parameterization preserves coupled valuations and both clocks through arbitrarily many quotient bursts.

***

In the L5184 original family, take a DP^p exit z=2^(3q+r)u-5 with p,q>=1, r in {1,2,3} and u positive odd. Writing the full source word as (3^a n+B)/2^L, a=44+7p and L=67+11p, the original condition is exactly u=(B+5*2^L)2^(-(L+3q+r)) modulo 3^(a+1), together with n=(2^L z-B)/3^a>=N0. After q source OOE blocks and companion OE blocks, the boundary is X=2^r3^(2q)u-5, Y=2^(q+r)3^q u+1 at literal clocks L+3q,L-2+2q and Q clocks 19+2p+q,13+2p+q. The map n to pi(X) is injective. Every finite q occurs; the two post-exit Q windows have no common state and the source window stays above its original rank.

**Dependency roles.** [[theory/models_computation/sparse_transport/L5184_mixed_translation_returns/_index|L5184 supplies the actual prefix, exact ternary conditions and positive cylinder realization]].

## Standing and verification

The [proof](_proof.md) is author-recorded, tier 0. No independent
review or formal verification is claimed. The [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/_index|exact exit and boundary evidence]] reconstructs the stated finite certificates;
the universal conclusions use the written reductions, not sampling.

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/exits/main.py
```

## Roadmap

The stated proposition is proved at author standing. Its application
to every original remains open in [[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/sparse_boundaries|the positive boundary transport sketch]].
