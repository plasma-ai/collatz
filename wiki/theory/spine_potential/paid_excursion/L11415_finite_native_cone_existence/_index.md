---
name: theory/spine_potential/paid_excursion/L11415_finite_native_cone_existence
title: "L11415: Finite native cone existence"
desc: "Every sufficiently wide binary window has a positive conic representation, with explicit dual and Cramer bounds that do not pay the asymptotic price."
tags: []
sources: []
id: L11415
statement: |
  Let p>q>=2 be coprime, h,K>=1 and e_0,...,e_(h+K-1) binary.
  Put s_j=(e_j,...,e_(j+h-1)), M_j=p s_j-q s_(j+1), and
  B_h=h(h-1)!p^(h-1). If (p/q)^K>B_h, there exist integers
  C>0 and b_j>=0 with sum_(j<K)b_j M_j=C s_0.
  They may be chosen with at most h nonzero b_j,
  C<=h!p^h and b_j<=h!p^(h-1). Thus the conic certificate
  of L11414 exists for every binary window of width
  K>log(B_h)/log(p/q)=O(h log h) for fixed p,q.
status: proved
tier: 0
depends_on: ["L11414"]
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T16:46:16Z
---

# L11415: Finite native cone existence

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11415_finite_native_cone_existence/_proof|_proof]]: Every sufficiently wide binary window has a positive conic representation, with explicit dual and Cramer bounds that do not pay the asymptotic price.

***

This author-recorded existence theorem supplies a finite vector for [[theory/spine_potential/paid_excursion/L11414_native_positive_conic_certificate/_index|the native conic consumer]]. It proves neither that its primitive denominator is large nor that its paid norm is small.

The [complete author argument](_proof.md) has not received independent verification.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/evidence/_index|exact local evidence]] recomputes the finite
witnesses and controls. It supplies no asymptotic estimate or independent tier.

## Roadmap

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/conic_prices/_index|whole-source sketch and remaining conic price]]
distinguishes this finite result from the unproved native exclusions and L529.
