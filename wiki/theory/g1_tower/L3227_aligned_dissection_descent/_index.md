---
name: theory/g1_tower/L3227_aligned_dissection_descent
desc: "Aligned branch multipliers descend exactly to block contacts, with a coefficient-cost bound."
tags: []
sources: []
id: L3227
statement: |
  Let G(X)=sum_(j=0..L-1)c_j X^j G_j(X^L), with L>=1 and c_j nonzero
  in a characteristic-zero field. Degree-at-most-n polynomials C_j,
  n>=0, satisfy C_j(1)/c_j=U independently of j if and only if they
  are the prescribed branch multipliers of a unique polynomial B
  of degree at most Ln. Then B(1)=U and
  Fold_L(BG)=sum_j C_j G_j, where Fold_L sums each consecutive
  block of L coefficients. Over Q or R,
  ||B||_1 <= (4n+1) sum_j ||C_j/c_j||_1.
  Uniqueness concerns the prescribed multiplier tuple, not an arbitrary
  functional identity when the branch series satisfy further relations.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:20:00Z
updated: 2026-10-27T23:27:00Z
---

# theory/g1_tower/L3227_aligned_dissection_descent

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3227_aligned_dissection_descent/_proof|_proof]]: Explicit inverse of aligned phase subdivision and its partial-sum norm bound.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the explicit inverse; it keeps the branch scalars and their denominators.

**How to verify.** Read the polynomial identity and run the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/evidence/_index|exact complete-lift descent and coefficient-cost comparisons]].

## Roadmap

The algebraic descent is closed at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/_index|paid block-contact construction uses it to change the contact equations]].
No cofinal coefficient-height estimate is part of this claim.
