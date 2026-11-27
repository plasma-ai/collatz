---
name: theory/g1_tower/L3992_integral_four_mode_inverse
desc: "Universal weighted inverse integrality fails at explicit TM windows."
tags: []
sources: []
id: L3992
statement: |
  For every d>=1 and b>=1, let M=(m_(b+i+j)) be the four-mode TM
  matrix of L3991 and S=diag(3^(22i)). Then M is invertible and
  the inverse of A=3^(-22b-24) S^(-1) M S^(-1) has every entry in Z_3.
status: refuted
tier: 0
depends_on: [L3991]
created: 2026-10-29T07:45:00Z
updated: 2026-10-29T08:00:06Z
---

# theory/g1_tower/L3992_integral_four_mode_inverse

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3992_integral_four_mode_inverse/_refutation|_refutation]]: Exact Smith witnesses give weighted inverse loss four at two TM windows.

[[theory/g1_tower/L3992_integral_four_mode_inverse/evidence/_index|evidence/]]: Reconstruct both exact Smith counterexamples to universal weighted inverse integrality.

***

**Standing.** Refuted as stated, author-recorded at tier 0. The [counterexamples](_refutation.md) have mu=4. No independent verification is claimed.

**Dependency roles.** [[theory/g1_tower/L3991_four_mode_coefficient_replacement/_index|L3991 defines the original four-mode matrix and proves the Smith interpretation of its inverse loss]].

The [evidence](evidence/_index.md) reconstructs both exact witnesses; it does not read a cached success result.

## Roadmap

The stated universal assertion is refuted. The weaker mu<10b-3 condition remains open in [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/growing_derivative_faces|the coupled-state repair]].
