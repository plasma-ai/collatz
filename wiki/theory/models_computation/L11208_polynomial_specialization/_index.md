---
name: theory/models_computation/L11208_polynomial_specialization
title: "Integral specialization quotient and exact value lifts"
desc: "The rational-point factor accounts for all zero evaluations, and polynomial lifts preserve every actual rational image direction."
tags: []
sources: []
id: L11208
statement: |
  Use the polynomial kernel K of L11207. Let M_D be its integral
  polynomial tuples of degree at most D, M_-1=0, and E_D the abelian
  image under P -> (z0^(-j)P_j(q0))_j. For every D>=0,
  0 -> M_(D-1) --(6561Q-1024)--> M_D -> E_D -> 0 is exact.
  Its image rank is #{i:delta_i<=D}; it is d+1-n if D>=max_i delta_i.
  Every nonzero vector in the actual rational kernel of L11178 has a
  polynomial kernel lift specializing to a nonzero rational scalar times
  that vector after inverse z0 column scaling. Whenever its complete
  original pair is nonzero, the lift gives the same primitive original
  pair up to sign, after the entire denominator and individual gcd.
  No integral image equality or uniform lift height bound is asserted.
status: proved
tier: 0
depends_on: [L11178, L11207, L13280]
created: 2026-10-29T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Integral specialization quotient and exact value lifts

[[theory/models_computation/_index|..]]

[[theory/models_computation/L11208_polynomial_specialization/_proof|_proof]]: The rational-point factor accounts for all zero evaluations, and polynomial lifts preserve every actual rational image direction.

***

**Standing.** Author-recorded, tier 0; no independent whole-statement review.

The [proof](_proof.md) uses
[[theory/models_computation/L11207_polynomial_quadratic_kernel/_index|the polynomial module and its degree formula]],
[[theory/models_computation/L13280_quadratic_source_full_spark/_index|the nonzero actual pivot minors]]
and [[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|the complete source pair]].
The quotient has bounded rational rank even when M_D has many coefficient
variables. This explains a limitation of a dimension-only selection argument;
it does not prohibit polynomial lifts or inexpensive individual image pairs.

## Roadmap

The exact sequence and rational-direction lifting are complete. A uniform
[[research/models_computation/source_arithmetic_tools/mahler/polynomial_selection|useful representative after specialization]]
still requires arithmetic height control.
