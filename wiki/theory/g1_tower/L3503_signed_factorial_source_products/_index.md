---
name: theory/g1_tower/L3503_signed_factorial_source_products
title: Signed factorial products with literal source cost
desc: |
  Growing signed products have exact contact and primitive costs, but the pair retains the original common roots.
tags: []
sources: []
id: L3503
statement: |
  Let p>=3 be odd, e in {1,-1}, f an integer-coefficient formal power
  series, alpha=-e f(2/p), and
  C in Z[q,Z] have q-degree at most L, Z-degree at most D, and
  C(q,-e f(q))=O(q^(M+1)) with M>=L. Let
  p^L C(2/p,Z)=g z(Z), with g>0 the full content and z nonconstant
  primitive, and suppose v2(z(alpha))>=k>=0 and
  2^(L+1) divides p*g*2^k. Put t=p*g*2^k/2^(L+1).
  For d>=1 and epsilon in {1,-1}, the literal product
  C_(d,epsilon)=product_(j=0)^(d-1)(C-epsilon*j*t*q^(L+1))
  has bounds L'=d(L+1)-1, D'=dD, M'=L'+M-L and evaluated image
  p^(d-1)g^d S_epsilon, where S_epsilon=product_(j=0)^(d-1)(z-epsilon*j*2^k).
  For h=content(S_epsilon), its primitive order is at least
  max(0,dk+v2(d!)-v2(h)). If U_B is the full graded source cost and
  G_B=2^k g/U_B for B>=1, the output gain is at least
  oddpart(h)*2^v2(d!)/product_(j=0)^(d-1)(G_B^(-1)+j).
  The two primitive output polynomials have gcd z up to sign. Thus the
  pair preserves exactly the original polynomial's common roots.
status: proved
tier: 0
depends_on: [L3498]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:31:25Z
---

# Signed factorial products with literal source cost

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3503_signed_factorial_source_products/_proof|_proof]]: Growing signed products have exact contact and primitive costs, but the pair retains the original common roots.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or Lean proof is claimed.

**Dependency role.** [[theory/g1_tower/L3498_graded_source_ceiling/_index|L3498 supplies the literal graded product norm]].

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/_index|paid prefix construction]] explains the
role and limits of this result in the L527 argument. Its
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/evidence/_index|portable evidence]] checks actual lifts,
primitive contents and original-bank controls.

## Roadmap

The stated construction is proved at its recorded standing. Its use in a
cofinal certificate supplier for arbitrary H1 remains open.
