---
name: theory/g1_tower/L3194_hankel_carry_embedding
desc: Every square deposit cofactor is a restricted-degree row of the complete original-prefix carry kernel.
tags: []
sources: []
id: L3194
statement: |
  Let f(q)=sum_{j>=0}c_j q^j be an integer formal power series,
  and let Y be an indeterminate.
  Put G=(f+Y)/(2-3q), L_j=2^{j+1}G_j. For integers m>=0 and k>=2,
  let n=m+k-1, N=m+2k-1, and form C_{ij}=c_{m+i+j}, 1<=i<k,
  0<=j<k. Let u_j=(-1)^j det C with column j deleted, and
  P(q)=sum_j u_j q^{k-1-j}. Then [Pf]_l=0 for n<l<N. With
  B=[Pf]_{<=n} and Lambda=3^n(YP(2/3)+B(2/3)),
  Lambda=2^N det(G_{m+i+j})_{0<=i,j<k} and
  det(L_{m+i+j})_{0<=i,j<k}=2^{(k-1)n}Lambda.
  The weighted coefficient norm satisfies D_n(P)=3^m D_{k-1}(P).
  Whenever the affine image is nonzero, these expressions have the same
  primitive original-seed image after the full coefficient gcd.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T20:10:00Z
updated: 2026-10-26T20:28:47Z
---

# theory/g1_tower/L3194_hankel_carry_embedding

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3194_hankel_carry_embedding/_proof|_proof]]: Every square deposit cofactor is a restricted-degree row of the complete original-prefix carry kernel.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
is complete at the stated scope; the finite checks are author evidence,
not an independent verification of the infinite argument.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/_index|integer-carry sketch]] states how this result
changes the remaining primitive-height problem and what it does not prove.

## How to verify

Read the proof and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/evidence/_index|exact finite coverage and controls]].
From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/evidence/main.py
```

## Roadmap

The stated result is complete; no independent review is recorded.
