---
name: theory/g2_divergence/L11551_paid_mersenne_depth_family
title: A paid original family with small deposits and large complete depth
desc: Let k>=3, a=1 for odd k and a=2 for even k, Z=a*2^(11k)-16, L=11k-10+v_2(a), and M=(Z-752)/256=2^(L+2)-3.
  The positive native input Z-1 is three-divisible, has depth four, and follows (11110111000)^k.
  The unchanged original M-1 is strictly J9-cheaper with price ratio <2^-40, has two actual
  even steps to 2^L-1, whole relative deposit 3/M over them, and complete initial D(M-1)=3L-4.
  This is a finite-head family and asserts neither infinite input realizability nor a failure
  of cofinal H2.
tags: []
sources: []
id: L11551
statement: Let k>=3, a=1 for odd k and a=2 for even k, Z=a*2^(11k)-16, L=11k-10+v_2(a), and
  M=(Z-752)/256=2^(L+2)-3. The positive native input Z-1 is three-divisible, has depth four,
  and follows (11110111000)^k. The unchanged original M-1 is strictly J9-cheaper with price
  ratio <2^-40, has two actual even steps to 2^L-1, whole relative deposit 3/M over them,
  and complete initial D(M-1)=3L-4. This is a finite-head family and asserts neither infinite
  input realizability nor a failure of cofinal H2.
status: proved
tier: 0
depends_on: []
created: '2026-10-29T00:00:00Z'
updated: 2026-10-29T09:58:33Z
---

# A paid original family with small deposits and large complete depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11551_paid_mersenne_depth_family/_proof|_proof]]: Complete author argument, with its ordinary-integer scope and remaining limitations.

***

The [proof](_proof.md) is author-recorded, tier 0. No independent
review is claimed. Its [[research/g2_original_source_carry/original_arithmetic/evidence/_index|executable evidence]] checks the stated
finite witnesses; the all-length conclusion follows from the argument.

## Roadmap

A whole source still needs cofinal complete-depth coverage. Large initial D on a varying family is not a counterexample to that property, and none of the convergent input fixtures satisfies the complete-minimum hypothesis.
