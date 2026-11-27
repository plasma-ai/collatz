---
name: theory/g1_tower/L3666_proportional_gap_newton_products
desc: Complete primitive Newton products have a negative cubic value-height margin at multipliers
  three and five.
tags: []
sources: []
id: L3666
statement: 'Let a be 3 or 5, eta in {1,-1}, and sigma_t=-B_t/A_t in L3650''s

  original-bank affine recurrence. For every integer n>=1 let F_n be the complete primitive

  integer polynomial proportional to product_(0<=j<n)(x-sigma_(10j)).

  Then v2(F_n(rho))=(65/3)n^3+O(n^2) and

  log2||F_n||_1=(50/3)log2(a)n^3+O_a(n^2). Their difference has

  strictly negative cubic coefficient. Repeating the zero node once

  and omitting the last node leaves the same leading coefficients.

  This conclusion concerns these product families, not arbitrary linear

  combinations of Newton polynomials or mixed minors.'
status: proved
tier: 0
depends_on:
- L3650
created: 2026-10-27T12:29:05Z
updated: 2026-10-27T12:29:05Z
---

# theory/g1_tower/L3666_proportional_gap_newton_products

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3666_proportional_gap_newton_products/_proof|_proof]]: Complete primitive Newton products have a negative cubic value-height margin at multipliers three and five. Proof and scope.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is a complete
argument at the stated scope; no independent review or formal verification is
claimed. Finite checks are supplied by the
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|re-runnable construction evidence]],
whose success does not establish a cofinal height theorem.

**Dependency roles.** [[theory/g1_tower/L3650_proportional_gap_normalization/_index|L3650 supplies the original-bank affine coefficients and clocks]].

## Roadmap

The obstruction for these products is closed. [[research/spine_potential/g1_tower_kill_l527/proportional_gap/newton_frames|Divided differences and confluent frames have separate finite tests; their failure does not close the rational-image or mixed-minor routes]].
