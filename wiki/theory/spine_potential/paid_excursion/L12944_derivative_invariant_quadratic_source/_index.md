---
name: theory/spine_potential/paid_excursion/L12944_derivative_invariant_quadratic_source
title: "L12944: Geometric derivative invariance retains offset cost"
desc: "Geometric derivative invariance retains offset cost."
tags: []
sources: []
id: L12944
statement: |
  In the actual quadratic transport, put a_j=3^O_j/16^j and suppose
  D_a P=0. Then P(X_0,...,X_K)=P(v_0,...,v_K), where v_j=X_j-m a_j>=0,
  and |P(X)|<=sum |c_jk|v_jv_k with v_j<=(81/16)^j-1. More generally,
  if a homogeneous polynomial of integer degree d>=1 with D_a P=0 obeys
  Q_i=16^(-di)Q_0 for 0<=i<=h, any repeated length-K block word among
  these starts forces Q_0=0. Thus Q_0!=0 requires h+1 distinct words
  and in particular h+1<=16^K.
status: proved
tier: 0
depends_on: [L12940]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T23:49:59Z
---

# L12944: Geometric derivative invariance retains offset cost

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L12944_derivative_invariant_quadratic_source/_proof|_proof]]: Geometric derivative invariance retains offset cost.

***

The [complete author argument](_proof.md) is recorded at tier 0. It has no independent review or formal verification.

[[theory/spine_potential/paid_excursion/L12940_actual_quadratic_transport/_index|L12940]] supplies the actual quadratic transport and original value.

## Verification

The [[research/spine_potential/paid_excursion/overlapping_relations/evidence/_index|complete finite checks and retained witnesses]] reconstruct the arithmetic examples. They neither prove an asymptotic supplier nor confer an independent tier.

## Roadmap

The stated result is closed at author scope. The source-dependent asymptotic supplier remains open in the linked research argument. The [[research/spine_potential/paid_excursion/overlapping_relations/_index|full proof sketch, controls and exact remaining gap]] explain the role of this claim.
