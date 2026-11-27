---
name: theory/g1_tower/L3970_complete_source_function_zero
desc: "A coefficient-valuation-spread bound for nonlinear formal functions in the complete binary-defect source."
tags: []
sources: []
id: L3970
statement: |
  Let epsilon_n be any binary sequence, E_n=sum_(j<=n)epsilon_j,
  r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
  c0=-51/5, c1=(56/5)(32/27)^5, and
  f_n=r^E_n q^binom(n,2)(c0 z0^n+c1 z1^n).
  Set T(Z)=sum_(n>=1) f_n Z^n. For every e,k>=1,
  v2([Z^(e k)]T^e)=e(5k^2+33k+E_k).
  If P(Z,Y) is nonzero in Q[Z,Y], has Y-degree e>=1 and Z-degree at most m,
  and W is the difference between the greatest and least 2-valuations of its
  nonzero coefficients, then ord_0 P(Z,T(Z))<=4e(m+e+W+10)+m.
  In particular T is transcendental as a formal function over Q(Z).
  No conclusion about its value at Z=1 is asserted.
status: proved
tier: 0
depends_on: [L3969]
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# theory/g1_tower/L3970_complete_source_function_zero

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3970_complete_source_function_zero/_proof|_proof]]: A coefficient-valuation-spread bound for nonlinear formal functions in the complete binary-defect source.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g1_tower/L3970_complete_source_function_zero/_proof|proof gives the complete argument at the stated scope]].
No independent examination or higher verification tier is claimed.

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 supplies the complete source identity and exact coefficient valuations]].
The valuation spread W is measured in P(Z,T), after any translation from
Phi to T. Function nonvanishing does not certify nonvanishing, affordable
height or integrality after specialization at Z=1.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/evidence/_index|The finite evidence reconstructs exact source polynomials, content, valuations and controls]].
It tests identities and specified examples; it does not prove a cofinal
price estimate or a special-value irrationality theorem.

## Roadmap

The stated result has no open proof step. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index|whole-target sketch]] keeps affordable original-source
values and arbitrary-H1 selection open. Neither is a conclusion of this card.
