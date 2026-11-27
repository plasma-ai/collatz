---
name: theory/g1_tower/L12069_full_rank_primitive_closure/_proof
desc: "Author proof: Unrestricted integer combinations followed by full primitive reduction of a full-rank coefficient lattice produce every primitive polynomial of the allowed degree."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L12069_full_rank_primitive_closure/_proof

***

The quotient Z^(n+1)/L is finite. If c is its order, then c times
every integer coefficient vector lies in L. For a primitive vector q,
the full gcd of the coefficients of cq is c. Dividing that content
returns q, up to sign. Conversely every nonzero integer vector has a
primitive part. This proves both inclusions.

The consequence concerns the entire unrestricted closure. A finite LLL
output list need not enumerate it. Nor does the result preserve a
promised divisor through division for free: if cQ has fixed divisor
2^V, the guaranteed divisor after division loses v2(c). An actual-word
valuation estimate with this loss explicitly charged can still carry
information outside the source congruence. No impossibility theorem
for such charged modules follows.
