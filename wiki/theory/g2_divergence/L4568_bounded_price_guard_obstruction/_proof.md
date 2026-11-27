---
name: theory/g2_divergence/L4568_bounded_price_guard_obstruction/_proof
title: A uniform inverse-price ceiling cannot install every source guard — proof
desc: Complete author-recorded argument with its exact ordinary-source scope.
tags: []
sources: []
created: '2026-10-27T03:43:21Z'
updated: '2026-10-27T03:43:21Z'
---

# A uniform inverse-price ceiling cannot install every source guard — proof

***

If a positive integer u reaches root a through a forward word of
length ell and odd count o, its ordinary affine identity is

    a=(3^o*u+C)/2^ell,   C>=0.

Consequently u<=lambda*a. Along an inverse path from1 with every price
at most H, all vertices therefore lie in the finite set1,...,floor(H).
Every directed cycle in this graph has inverse price greater than one:
its reversed positive forward cycle satisfies u=P*u+C with C>0, hence
P<1. A cycle cannot be all-even on positive integers, so C is indeed positive.

Let N be the finite vertex count. If there are simple cycles, their
minimum inverse price rho is greater than one. Delete simple cycles
successively from a walk of length ell. The remaining simple path has
length at most N-1 and price at least (2/3)^(N-1). At least
(ell-N+1)/N cycles have been deleted, each of length at most N. Thus the
walk's final price is at least

    (2/3)^(N-1)*rho^((ell-N+1)/N).

Its ceiling H bounds ell. In a graph without cycles ell<=N-1 directly.
There are finitely many paths of bounded length, proving finiteness and
the existence of M(H). An endpoint cap alone gives no finite vertex set.

Fix k=M(H)+1 and n=1+103*3^k*q. Up to k odd inverse steps, a proposed
path from n shadows a literal positive path from1. At a prefix with
o<=k their values differ by

    103*2^ell*3^(k-o)*q.                              (1)

Before the next odd inverse, o<k, so its modulo-three guard is the same
at both roots. This proves the shadow assertion by induction. The path
cannot reach k odd steps while respecting H, by the definition of M(H).
Hence it has at most M(H) odd steps, and its whole shadow from1 is literal.

Equation(1) preserves the terminal phase modulo103 and, for a nonempty
word, parity. A terminal x=189 mod206 would give a positive odd ancestor
u=189 mod206 of1 with final price at most16. The height bound gives
u<=16, whereas the smallest positive integer in that phase is189.
The empty word fails the phase too. This proves the claimed exclusion.

The union of all prefixes of a finite dictionary has a finite price
maximum H. Its exclusion class is unbounded, proving the final assertion.
This is universal phase coverage, not an assertion about which residues
contain divergent inputs.

Ordinary integrality is essential to the finite vertex set and the inverse
guards. For 3x-1, the positive fixed point1 has inverse cycle price2/3;
its arbitrarily many repetitions violate this finite-tree conclusion.
The positive-carry observation extends to the 5x+1 map, whose positive
cycle1,3,8,4,2,1 has inverse price32/25. It supplies no divergence
exclusion for that map.
