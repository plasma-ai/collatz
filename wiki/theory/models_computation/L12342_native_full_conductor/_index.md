---
name: theory/models_computation/L12342_native_full_conductor
title: "Unit-order native interpolation and full primitive conductor"
desc: "Balanced native contact has invertible original-image coordinates at a unit parity order, with exact odd clearing, affine content and quotient norm."
tags: []
sources: []
id: L12342
statement: |
  Let x_0=N>0 be an integer native shortcut prefix for a in {3,5},
  b in {-1,1}, with positive states through m=2d and d>=1. Set
  e_j=x_j mod2 and o_j=sum_(i<j)e_i. Use either z_j=x_j,
  f_j=e_j((a-1)x_j+b), or z_j=x_j/a^o_j,
  f_j=b e_j/a^o_(j+1). Suppose det(e_(i+j+1))_(i,j<d) is odd.
  For E=sum_(j<m)f_j X^j, the degree-at-most-d rational contact
  space AE-P=0 mod X^m maps isomorphically to Q^2 by
  (A,P) -> (A(2),(N A(2)+P(2))/2^m), and its Z_(2) contact
  lattice maps isomorphically to Z_(2)^2. Let Q0=(A0,P0),
  Q1=(A1,P1) be the inverse images of (1,0),(0,1). Their
  coefficient denominators are odd. For coprime odd integers u,v,
  the least coefficient clearing D of uQ0+vQ1 is odd; the cleared
  polynomial vector is primitive and its original affine content is
  exactly D. The primitive original pair is (u,2^m v-Nu), with
  exact value 2^m v and valuation m. Its fully refunded polynomial
  bill is F_d(u,v)=N sum_j |uA0_j+vA1_j|2^j+
  sum_j |uP0_j+vP1_j|2^j. The minimum of F_d over odd integer
  u,v exists, has coprime minimizers and is at least 2^m. For any
  integral basis of the saturated contact lattice, A1P2-A2P1 is
  kappa X^m with kappa odd, equal to its original-image determinant.
status: proved
tier: 0
depends_on: ["L11171"]
created: 2026-10-29T09:50:00Z
updated: 2026-12-09T08:08:24Z
---

# Unit-order native interpolation and full primitive conductor

[[theory/models_computation/_index|..]]

[[theory/models_computation/L12342_native_full_conductor/_proof|_proof]]: Complete original-source algebra and price for the stated native interpolation construction.

***

The [complete proof](_proof.md) retains the unchanged ordinary original,
every prefix and full endpoint, all coefficient denominators and the actual
affine content. The [native research argument](../../../research/models_computation/native_source_modules/full_conductor.md)
states its conditional no-divergence consumer and all remaining height,
order-overlap, cycle and occurrence obligations.

**Dependency roles.** [[theory/models_computation/L11171_native_source_modules/_index|L11171]] supplies the complete native endpoint identity.

**Verification.** Author-recorded, tier0. The shared
[[research/models_computation/native_source_modules/evidence/_index|local executable evidence]]
checks the exact finite domains, including signed and quinary controls.
No independent examination, Lean proof, uniform height supplier or
Collatz resolution is claimed. The algebra also applies to hypothetical
quinary divergence; a positive ternary exclusion needs an additional
source-conditioned height input.

## Roadmap

The stated unit-parity-order invertible image coordinates and quotient norm are closed at author standing (tier 0; no independent review or Lean formalization). Supplying the source-conditioned height, order-overlap, cycle, and occurrence obligations remains open in the linked native full-conductor research argument.
