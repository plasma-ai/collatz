---
name: theory/models_computation/L12344_dyadic_contact_floor
title: "Finite dyadic contact attains the primitive arithmetic floor"
desc: "Finite coefficient congruences admit positive lifts at their exact primitive floor after complete clearing and affine content refunds."
tags: []
sources: []
id: L12344
statement: |
  Let N,d be positive integers, M=2d, T=2^M>N, and E in Z_(2)[X].
  Suppose polynomials A0,P0 over Z_(2), each of degree at most d,
  satisfy A0E-P0 in (2,X)^M and A0(2)=1, P0(2)=T-N.
  Then there are such A,P with every coefficient in degrees 0,...,d
  strictly positive. Their least common coefficient denominator D is odd,
  the cleared polynomial vector is primitive, and its original affine
  pair is D(1,T-N), of entire content D. Its primitive value at N
  is exactly T and its fully refunded weighted bill
  N sum_j |A_j|2^j+sum_j |P_j|2^j is T.
  Also, for any prescribed odd integer D>=(d+1)T, a nonnegative
  integral row (Aint,Pint) with images (D,D(T-N)) and
  Aint E-Pint in (2,X)^M exists. Its entire affine content is D;
  if g is its polynomial coefficient gcd, its rational row divided by D
  has least clearing and affine content D/g, with the same paid floor T.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T15:55:00Z
updated: 2026-12-09T09:10:34Z
---

# Finite dyadic contact attains the primitive arithmetic floor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12344_dyadic_contact_floor/_proof|_proof]]: Complete author derivation with original source, all denominator and content costs, and exact control boundaries.

***

The [complete author proof](_proof.md) states the full source,
denominator, endpoint and control scope. The
[[research/models_computation/native_source_modules/evidence/_index|shared exact evidence]]
reconstructs its finite tests; these supplement the written proof and
award no independent standing. The
[[research/models_computation/native_source_modules/dyadic_contact|research argument]]
identifies the remaining useful-price and native-occurrence obligations.

Author-recorded, tier 0. No uniform source supplier, pillar, whole
conjecture, independently confirmed keystone or independent examination is claimed.

## Roadmap

The stated primitive-floor positive lift theorem is closed at author standing (tier 0; no independent review or Lean formalization). Discharging the useful-price and native-occurrence obligations in [[research/models_computation/native_source_modules/dyadic_contact|the dyadic-contact research argument]] remains open.
