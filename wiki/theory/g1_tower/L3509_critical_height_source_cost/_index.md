---
name: theory/g1_tower/L3509_critical_height_source_cost
title: Cheap nonzero source images at critical coefficient height
desc: Degree twenty supplies paid nonzero images for the critical coefficient growth forced by every divergent positive integer orbit; root separation remains separate.
tags: []
sources: []
id: L3509
statement: |
  Let f be an integer formal power series, q=2/3, and suppose
  E(N)=log2 max_(0<=n<=N) max(1,|f_n|q^n)=o(N).
  For every fixed b>=1 and all sufficiently large L there is an integer
  polynomial Q(x,z), of z-degree at most 20 and x-degree ell<=L,
  such that Q(q,z) is not the zero polynomial,
  ord_x Q(x,f(x))>=2L+1, and
  log2 W_(ell,b)(Q)<=59L/30+o(L), where
  W_(ell,b)(Q)=sum_(i,k)|Q_(i,k)|2^i 3^(ell-i)b^k.
  Its cleared image 3^ell Q(q,z), with full coefficient content g,
  has certified primitive paid gain at least 2^(L/30-o(L)).
  No nonvanishing at a specified integer z is asserted.
  For any fixed odd p>=3 the same existence of gains tending to infinity
  holds with q=2/p, some fixed z-degree, and contact floor(cL)+1
  for any fixed c>log2 p. Every divergent positive integer shortcut
  orbit with odd multiplier p and offset e in {1,-1} has an original
  block series satisfying the corresponding critical coefficient bound.
status: proved
tier: 0
depends_on: [L3508]
created: 2026-10-27T12:05:55Z
updated: 2026-10-27T12:18:31Z
---

# Cheap nonzero source images at critical coefficient height

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3509_critical_height_source_cost/_proof|_proof]]: Degree twenty supplies paid nonzero images for the critical coefficient growth forced by every divergent positive integer orbit; root separation remains separate.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or Lean proof is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/_index|whole-source argument]] explains this result's role and its limits in
the L527 sketch. The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/growing_sources/evidence/_index|exact evidence]] reconstructs finite sources,
their literal costs and arithmetic controls; finite checks do not replace
the infinite proof.

## Roadmap

The stated proposition has no remaining proof gap at its recorded standing.
Root separation at controlled integer source height on arbitrary H1 prefixes
remains a separate open obligation in the linked research argument.
