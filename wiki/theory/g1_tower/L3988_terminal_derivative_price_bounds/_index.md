---
name: theory/g1_tower/L3988_terminal_derivative_price_bounds
desc: "Terminal linear and quadratic Hasse derivatives of complete critical pencils lose uniformly after full primitive division."
tags: []
sources: []
id: L3988
statement: |
  For the complete original Thue-Morse source and critical pencils
  D_(N,a) defined in the proof, every a>=1,N>=2 has a primitive linear
  Hasse derivative Q=primitive(D^[N-1]) with Q(xi)!=0 and
  v2(Q(xi))<log2||Q||_1. Its source valuation is at most nu(a), and
  its leading three-valuation is the exact formula (P5). For every
  a>=1,N>=3 the primitive quadratic Q=primitive(D^[N-2]) likewise
  has nonzero source value and strictly negative gain; its source
  valuation is at most h2(a) in (P6), and its leading three-valuation
  is exactly (P8). Every coefficient gcd is included, with no condition
  on six-free content or on the full-pencil residual determinant.
  The original N=2,a=1 quadratic has positive gain and is excluded
  from the quadratic obstruction's range.
status: proved
tier: 0
depends_on: [L3969, L3981]
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T08:02:11Z
---

# theory/g1_tower/L3988_terminal_derivative_price_bounds

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3988_terminal_derivative_price_bounds/_proof|_proof]]: Terminal linear and quadratic Hasse derivatives of complete critical pencils lose uniformly after full primitive division.

[[theory/g1_tower/L3988_terminal_derivative_price_bounds/evidence/_index|evidence/]]: Rebuild complete shifted pencils for N=2,3,4,6,10 and a=1,2,5, testing both terminal degrees and the positive exception; normally seconds. --quick uses N=2,3,4.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the
scope and remaining limitations. No independent review or solution of
L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 supplies the complete heads and their entry valuations]]. [[theory/g1_tower/L3981_two_prime_complete_price/_index|L3981 supplies the exact size-two binary face and the complete size-two ternary head determinant]].

The [executable evidence](evidence/_index.md) checks the stated finite
instances; the quantified theorem follows from the written argument.

## Roadmap

The stated result has no open proof step. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/supplier_and_derivative_repairs|source-arithmetic repairs]]
retain the separate cofinal content, specialized-value, and arbitrary-H1 gaps.

[[theory/g1_tower/L3990_qualified_derivative_faces/_index|L3990 extends the price argument to growing remaining degree under explicit binary and ternary residual conditions]]. It does not supply uniform singular placement or close every derivative order.
