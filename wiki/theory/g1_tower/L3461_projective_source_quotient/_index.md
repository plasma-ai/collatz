---
name: theory/g1_tower/L3461_projective_source_quotient
desc: Independent source precision and full bank content turn rational contact lifts into integral certificates at exactly their real quotient cost.
tags: []
sources: []
id: L3461
statement: |
  Let K be an integer lattice, E its integer evaluation map, and C a
  weighted coefficient l1 norm with positive rational weights. For
  nonzero integer v in E(K tensor Q), the real minimum C_R(v) of C
  on the evaluation fiber is attained by a rational lift, and equals
  the attained minimum over positive integers mu of C(w)/mu for
  w in K with E(w)=mu*v. If a homogeneous integer bank form W_v
  has independently warranted precision p at one original integer
  M, full content g, and a nonzero guard, clearing any rational lift
  u by mu preserves the primitive form and gives the paid ratio
  2^(p+v2(mu)) odd(mu*g)/(mu*C(u))=2^p odd(g)/C(u).
  Clearing alone supplies no extra source precision. For rank-two
  evaluation and m coefficient coordinates, an explicit rational
  least weighted Euclidean lift has cost between C_R(v) and
  sqrt(m) C_R(v). On the retained burst source the two obstructed
  L3456 image directions have such full-content gains above 56 and
  57 bits; the original fixed integral-fiber lower bounds remain true.
status: proved
tier: 0
depends_on: [L3444, L3456]
created: 2026-10-27T14:58:22Z
updated: 2026-10-27T14:58:22Z
---

# theory/g1_tower/L3461_projective_source_quotient

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3461_projective_source_quotient/_proof|_proof]]: Rational attainment and homogeneous full-content cancellation give the exact quotient norm, with independent precision and complete prefix prices.

[[theory/g1_tower/L3461_projective_source_quotient/evidence/_index|evidence/]]: Exact rational quotient lifts of 22 retained image directions, with full original-prefix costs, actual image orders and unit-value controls.

***

**Standing.** Author-recorded proof and exact rational certificates, tier 0.

**Dependency roles.** [[theory/g1_tower/L3444_parameter_polynomial_suppliers/_index|L3444 supplies the actual parameter source and complete original-prefix form]].
[[theory/g1_tower/L3456_integral_lift_phase_bound/_index|L3456 supplies the specified expensive integral fibers and retained finite burst source]].
Their lower bounds are not contradicted: the repaired integral rows lie
over multiples of the old evaluated directions.

**How to verify.** Run
`uv run --no-sync python wiki/theory/g1_tower/L3461_projective_source_quotient/evidence/main.py`.
The driver reconstructs rational optimum lifts, clears them integrally,
and checks source congruence, actual image membership, full content and
the complete original-bank inequality. The unit-value and cyclic controls
check the precision and nonzero qualifications.

## Roadmap

The [[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/contact_lift_phases|cofinal H1 sketch]] may use the real quotient norm after independently warranting each direction's precision. Discrete integral-fiber phases alone cannot obstruct this enlarged family. The remaining link is a cofinal guarded quotient-norm bound with every original-prefix cost retained. No all-order H1 bound is asserted.
