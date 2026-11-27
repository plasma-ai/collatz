---
name: theory/g1_tower/L3991_four_mode_coefficient_replacement
desc: "A weighted inverse criterion pays every earlier deposit and every original coefficient."
tags: []
sources: []
id: L3991
statement: |
  For the complete critical TM heads let m_k be the four-mode sequence
  in (R4), M=(m_(b+i+j)) of size d, b>=1, and define the weighted
  inverse loss mu by (MI). If M is invertible and mu<10b-3, then
  the full original polynomial D_(d,b) has k3=-53d(b+d-1)+v3(det M),
  attained uniquely at its constant coefficient. For d>=3,
  mu<=tau4-6b-10, so tau4<16b+7 is sufficient. For every nonzero
  four-mode determinant its valuation obeys the explicit height bound
  (HB). The recurrence retains the complete prefix 35+27X.
  No uniform weighted inverse bound or six-free content estimate is asserted.
status: proved
tier: 0
depends_on: [L3981, L3990]
created: 2026-10-29T07:45:00Z
updated: 2026-10-29T10:39:08Z
---

# theory/g1_tower/L3991_four_mode_coefficient_replacement

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3991_four_mode_coefficient_replacement/_proof|_proof]]: Exact four-mode recurrence, weighted inverse replacement, Cramer window and ordinary-height bound.

[[theory/g1_tower/L3991_four_mode_coefficient_replacement/evidence/_index|evidence/]]: Rebuild literal head recurrences, 245 singular replacement windows, exact inverse certificates and the dyadic Schur obstruction.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives a conditional coefficient theorem, not a universal truncation rule or a solution of L527.

**Dependency roles.** [[theory/g1_tower/L3981_two_prime_complete_price/_index|L3981 supplies the complete original source and normalization]]. [[theory/g1_tower/L3990_qualified_derivative_faces/_index|L3990 supplies the nonconsecutive-minor bound used in Cramer's rule]].

The [evidence](evidence/_index.md) reconstructs literal heads, all 245 stated singular windows, coefficientwise tests and the dyadic Schur obstruction. [[theory/g1_tower/L3992_integral_four_mode_inverse/_index|The stronger universal integral-inverse assertion is false]].

## Roadmap

The conditional theorem has no open proof step. [[theory/g1_tower/L3993_cofinal_negacyclic_replacement/_index|A cofinal aligned singular selection satisfies mu<10b-3]], but [[theory/g1_tower/L3994_aligned_critical_full_content_loss/_index|its full primitive price is negative even after every coefficient gcd is divided]]. Other starts and the actual coupled Schur states remain possible coefficient inputs. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/growing_derivative_faces|whole-source sketch]] retains the separate derivative-placement, content and arbitrary-H1 gaps.
