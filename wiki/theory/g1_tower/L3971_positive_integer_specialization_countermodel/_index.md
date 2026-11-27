---
name: theory/g1_tower/L3971_positive_integer_specialization_countermodel
desc: "A positive rational-coefficient series with quadratic valuations and a rational two-adic special value."
tags: []
sources: []
id: L3971
statement: |
  There is a formal series G(Z)=1023+sum_(n>=1)g_n Z^n with rational coefficients,
  g_n>0, denominators supported at 3, v2(g_n)=10n^2,
  g_(n-1)g_(n+1)/g_n^2<4194304/43046721<1/4 for n>=2,
  logarithmic coefficient height O(n^2), and logarithmic height of
  g_(n+1)/g_n equal to O(n). Its real value at 1 is positive and finite,
  whereas G(1)=-1 in Q_2, so -G(1) is the positive integer 1.
  G is transcendental over Q(Z) as a formal function.
  This is an abstract series counterexample, not a Collatz word or orbit.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# theory/g1_tower/L3971_positive_integer_specialization_countermodel

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3971_positive_integer_specialization_countermodel/_proof|_proof]]: A positive rational-coefficient series with quadratic valuations and a rational two-adic special value.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g1_tower/L3971_positive_integer_specialization_countermodel/_proof|proof gives the complete argument at the stated scope]].
No independent examination or higher verification tier is claimed.

The counterexample refutes an implication from the listed coarse
two-place estimates and formal-function nonvanishing to exclusion of a
positive integer source. Its coefficients are recursively chosen and do
not obey the complete binary-defect coefficient identities. It does not
refute a source-specific theorem or bound every polynomial's price.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/evidence/_index|The finite evidence reconstructs exact source polynomials, content, valuations and controls]].
It tests identities and specified examples; it does not prove a cofinal
price estimate or a special-value irrationality theorem.

## Roadmap

The stated result has no open proof step. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index|whole-target sketch]] keeps affordable original-source
values and arbitrary-H1 selection open. Neither is a conclusion of this card.
