---
name: theory/g1_tower/L3972_signed_branch_function_zero
desc: "An exact affine function zero estimate for every power-of-two signed branch split and its descent constraint."
tags: []
sources: []
id: L3972
statement: |
  Put sigma_n=(-1)^popcount(n) and S(Q,W)=sum_(n>=0)sigma_n Q^binom(n,2)W^n.
  Let Q be a nonzero rational with v2(Q)>0, b a positive power of two,
  D>=0, and F_j(Z)=S(Q^(b^2),Q^(b*j+binom(b,2))Z) for 0<=j<b.
  For polynomials P_j in Q[Z], of degree at most D and not all zero,
  ord_0 sum_j P_j(Z)F_j(Z)<=D+b(D+1)-1.
  For a nonzero rational vector c, a polynomial A(Y_1,...,Y_b) lies in
  Q[sum_j c_j Y_j] exactly when it is invariant under every translation
  Y->Y+t v with sum_j c_j v_j=0. Descending polynomials of total degree
  at most d form a space of dimension d+1. No relation among actual
  branch special values is assumed or ruled out.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# theory/g1_tower/L3972_signed_branch_function_zero

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3972_signed_branch_function_zero/_proof|_proof]]: An exact affine function zero estimate for every power-of-two signed branch split and its descent constraint.

***

**Standing.** Author-recorded, tier 0. The
[[theory/g1_tower/L3972_signed_branch_function_zero/_proof|proof gives the complete argument at the stated scope]].
No independent examination or higher verification tier is claimed.

The bound concerns formal functions. Independent branch coefficient
slots are not independent integer data. The descent statement treats
the branches as independent indeterminates and permits new relations at
their actual special values. At the complete Thue-Morse source the
signed Gaussian component has base Q=q^4; it is not the whole source.

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/evidence/_index|The finite evidence reconstructs exact source polynomials, content, valuations and controls]].
It tests identities and specified examples; it does not prove a cofinal
price estimate or a special-value irrationality theorem.

## Roadmap

The stated result has no open proof step. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/_index|whole-target sketch]] keeps affordable original-source
values and arbitrary-H1 selection open. Neither is a conclusion of this card.
