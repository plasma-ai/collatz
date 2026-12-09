---
name: theory/models_computation/L12343_native_original_pair_projection
title: "Balanced projection preserves the primitive original pair"
desc: "At a unit parity order every useful integral two-channel contact projects to balanced ordinary degree, with the exact original content and explicit cost retained."
tags: []
sources: []
id: L12343
statement: |
  Under L12342's native prefix and unit-order hypotheses, let
  integer polynomials A,B,P have degrees below m=2d and satisfy
  A E_full+B E_normalized-P=0 mod X^m. Put alpha=(A+B)(2),
  beta=P(2), assume N alpha+beta is nonzero, and set
  g=gcd(alpha,beta)>0. Then k=(N alpha+beta)/2^m is an integer.
  For the ordinary quotient basis Q0,Q1 of L12342, the balanced
  contact alpha Q0+k Q1 has degree at most d and exact original
  pair (alpha,beta). Its least coefficient clearing D is odd and
  its cleared original affine content is exactly Dg. After the
  actual content refund its primitive pair is (alpha/g,beta/g),
  preserving the whole value and its valuation. With weighted norm
  ||C||_2=sum_j |C_j|2^j, W=N(||A||_2+||B||_2)+||P||_2 and
  tau=max(F_d(1,N/2^m)/N,F_d(0,1)/2^m), its fully refunded
  polynomial bill is F_d(alpha,k)/g <= tau W/g. No uniform bound
  for tau or overlap with separately selected affordable orders
  is asserted.
status: proved
tier: 0
depends_on: ["L11171", "L12342"]
created: 2026-10-29T09:50:00Z
updated: 2026-12-09T08:08:24Z
---

# Balanced projection preserves the primitive original pair

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12343_native_original_pair_projection/_proof|_proof]]: Complete original-source algebra and price for the stated native interpolation construction.

***

The [complete proof](_proof.md) retains the unchanged ordinary original,
every prefix and full endpoint, all coefficient denominators and the actual
affine content. The [native research argument](../../../research/models_computation/native_source_modules/full_conductor.md)
states its conditional no-divergence consumer and all remaining height,
order-overlap, cycle and occurrence obligations.

**Dependency roles.** [[theory/models_computation/L11171_native_source_modules/_index|L11171]] supplies the complete native endpoint identity.
[[theory/models_computation/L12342_native_full_conductor/_index|L12342]] supplies the unit-order quotient basis, odd denominators and weighted norm.

**Verification.** Author-recorded, tier0. The shared
[[research/models_computation/native_source_modules/evidence/_index|local executable evidence]]
checks the exact finite domains, including signed and quinary controls.
No independent examination, Lean proof, uniform height supplier or
Collatz resolution is claimed. The algebra also applies to hypothetical
quinary divergence; a positive ternary exclusion needs an additional
source-conditioned height input.

## Roadmap

The stated balanced-degree projection of two-channel integral contacts is closed at author standing (tier 0; no independent review or Lean formalization). Supplying the source-conditioned height, order-overlap, cycle, and occurrence obligations remains open in the linked native full-conductor research argument.
