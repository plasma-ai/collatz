---
name: theory/spine_potential/paid_excursion/L12968_primitive_offset_ancestry/_proof
title: "L12968: Primitive return ancestry has one continuing chain"
desc: "Primitive return ancestry has one continuing chain."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# L12968: Primitive return ancestry has one continuing chain

***

Write the native shortcut state as x=y-1. Its k odd steps followed
by an even step give

    Y=(3^k a+1)/2,       y=2^k a,       a odd.

Conversely, an incoming edge to Y must satisfy 3^ell | 2Y-1 and
has predecessor y=2^ell(2Y-1)/3^ell. The quotient is odd, so its
2-valuation is exactly ell. This proves the complete predecessor list.

For ell=s the predecessor is coprime to 3. For ell<s it is divisible
by 3; then 2y-1 is not divisible by 3, so it has no predecessor in
the graph. Thus there is at most one continuing primitive predecessor
at any level, with all other choices being leaves. In particular,
if a forward predecessor is primitive, s=k. Every forward endpoint
of a block is itself coprime to 3.

For any edge with k>=4,

    Y > (1/2)(3/2)^k y,
    log Y-log y > k[log(3/2)-(log 2)/4].

The bracket is positive, since 3^4>2^5. All predecessors are smaller
than their endpoints. Along the unique continuing chain, telescoping
bounds the sum of its successive s values by log Y divided by the
bracket. At the level with parameter s there are at most s children.
Adding the root proves the vertex bound. Real-window restrictions,
including the partial k=4 branch, can only delete some of these
arithmetic edges.

This rules out an ancestry-amplification argument that needs repeated
branching from one endpoint. It does not exclude an increasing
infinite forward ray. The logarithmic ancestry bound supplies no
original-source upper excursion estimate.
