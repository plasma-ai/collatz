---
name: theory/spine_potential/paid_excursion/L11423_paid_pade_source_elimination
title: "L11423: Paid Pad\u00e9 source elimination"
desc: "Complete integer source divisibility and a Pad\u00e9 cofactor identity isolate a nonzero direction, with normalized approximation order."
tags: []
sources: []
id: L11423
statement: |
  Let p>q>=2 be coprime integers and qZ_(n+1)=pZ_n+a_n be an integer
  trajectory through h+K with 0<=a_n<=A, A>0, h>=1 and K>=1.
  If a nonzero integer c=(c_0,...,c_K) kills every carry row i<h, then
  q^h divides S_0=sum c_j Z_j and
  |S_0|<(K+1)||c||_infinity(|Z_0|+A/(p-q))(p/q)^K.
  With E=sum a_n z^n, ct=z^K c(1/z), P=(E ct mod z^K),
  N=sum c_j p^j q^(K-j), and Q=p^(K-1)P(q/p), one has
  q^K S_0=Z_0 N+Q. For two such vectors and K>=h+1,
  P_1 ct_2-P_2 ct_1=z^(K+h)D, deg D<=K-h-1, and
  p^(K-h-1)D(q/p)=(S_0(c_1)/q^h)N_2-(S_0(c_2)/q^h)N_1.
  A nonzero D vanishing at q/p has norm at least q. If r=ord_0(ct),
  the normalized rational form agrees with E through order K+h-r.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T20:45:21Z
---

# L11423: Paid Padé source elimination

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11423_paid_pade_source_elimination/_proof|_proof]]: Complete integer source divisibility and a Padé cofactor identity isolate a nonzero direction, with normalized approximation order.

***

This finite source-elimination identity supplies no cheap pair. Both vector heights, the unchanged original, its carry alphabet and the terminal state must be paid. Small cofactor rigidity does not remove the normalization correction or supply an asymptotic native exclusion.

The [complete author proof](_proof.md) has no independent verification.

## Verification

The [[research/spine_potential/paid_excursion/weighted_kernels/evidence/_index|retained exact witnesses]] test the finite identities and controls. They do not prove an open asymptotic bound or confer an independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/weighted_kernels/_index|full argument and exact remaining height gap]] retain the fixed original and every endpoint.
