---
name: theory/g0_cycles/unit_support/L10648_quadratic_unit_monomial_isolation
desc: |
  A monomial of positive norm-one units from distinct real quadratic fields cannot mix them into a quadratic unit.
tags: []
sources: []
id: L10648
statement: |
  Let F_1,...,F_h be distinct real quadratic fields and eta_i>1
  norm-one units in F_i. In their compositum K, if the monomial
  m=product eta_i^e_i, with integer exponents, belongs to a quadratic
  subfield of K, then at most one exponent is nonzero. If one is nonzero,
  the containing quadratic field is its original F_i. If m is rational,
  all exponents are zero. No independence of defining square classes
  is required.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T20:35:48Z
---

# theory/g0_cycles/unit_support/L10648_quadratic_unit_monomial_isolation

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L10648_quadratic_unit_monomial_isolation/_proof|_proof]]: A monomial of positive norm-one units from distinct real quadratic fields cannot mix them into a quadratic unit.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states
all hypotheses. No independent examination or whole-cycle exclusion is claimed.
The finite witnesses and computational reductions are rebuilt by [[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/evidence/_index|the exact junction evidence]].

## Roadmap

This closes the monomial-unit repair of
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/junction_constraints/return_arithmetic|the all-fundamental source case]].
Nonmonomial correspondences remain outside its scope and have no
ordinary matched target here.
