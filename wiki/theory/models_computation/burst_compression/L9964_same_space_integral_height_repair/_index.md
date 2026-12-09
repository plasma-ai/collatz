---
name: theory/models_computation/burst_compression/L9964_same_space_integral_height_repair
title: "A failed integral basis has a paid family in the same space"
desc: "Exact center witnesses show an unpaid reduced basis and a paid integral family in the same coefficient space, with all original prices retained."
tags: []
sources: []
id: L9964
statement: |
  For the center-defect word at n=6, the retained reduced polynomial kernel basis has degrees 22,32,25,22,22,22,33 and full evaluation rank seven, but its full unreduced evaluated price fails by more than 222 bits. Its degree-33 rational coefficient space has dimension 60 and is a proper subspace of the full dimension-66 coefficient kernel. The retained six integer quotient equations have coefficients of absolute value at most three. The same dimension-60 space contains seven integral rows of degrees 32,32,32,33,33,33,33 and coefficient height at most six, full evaluation rank seven, and complete original margin greater than 350 bits. A retained order-five center family has margin greater than 246 bits; a retained order-six Thue-Morse family has margin greater than 202 bits. These are finite existence and algorithm-failure statements.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:00:00Z
updated: 2026-12-09T08:08:24Z
---

# A failed integral basis has a paid family in the same space

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L9964_same_space_integral_height_repair/_proof|_proof]]: Complete author argument with the arithmetic scope and missing quantitative inputs stated.

***

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/ghost_recovery/evidence/_index|The exact witnesses and replay]] check these clauses by polynomial identities, rational module division, rank, Smith invariants and integer height comparisons. The [proof](_proof.md) explains the certificates and their limits. Neither the failing basis nor its successful repair decides [[theory/models_computation/burst_compression/L9965_cofinal_paid_ghost_supplier/_index|the cofinal height problem]].

## Roadmap

The stated finite center-witness basis failure and same-space integral repair are closed at author standing (tier 0; no independent review or Lean formalization). Resolving [[theory/models_computation/burst_compression/L9965_cofinal_paid_ghost_supplier/_index|the cofinal height problem L9965]] across arbitrary words remains open.
