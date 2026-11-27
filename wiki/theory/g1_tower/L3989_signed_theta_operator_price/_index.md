---
name: theory/g1_tower/L3989_signed_theta_operator_price
desc: "The signed theta has an exact shift-operator product, but its complete original affine heads lose for every k at least three."
tags: []
sources: []
id: L3989
statement: |
  For A f(Z)=Z f(QZ) and t_n=(-1)^popcount(n), the formal identity
  Theta_t(Q,Z)=product_(j>=0)(1-A^(2^j))1 holds, and the product through
  j<J is exactly the first 2^J terms. The naive scalar product instead
  has coefficient Q at Z^3, rather than Q^3. For the complete original
  Thue-Morse word after 1110, its direct head at 2k blocks is the
  primitive affine polynomial P_k(X)=3^(16k^2+37k+3)X+C_(t_k)+2^t_k,
  t_k=20k^2+57k+4, and v2(P_k(xi))=20k^2+67k+11+epsilon_k.
  Its gain is strictly negative for every integer k>=3, with positive
  finite exceptions at k=1,2. No bound on all operator-image directions
  is asserted.
status: proved
tier: 0
depends_on: [L3969]
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T05:27:10Z
---

# theory/g1_tower/L3989_signed_theta_operator_price

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3989_signed_theta_operator_price/_proof|_proof]]: The signed theta has an exact shift-operator product, but its complete original affine heads lose for every k at least three.

[[theory/g1_tower/L3989_signed_theta_operator_price/evidence/_index|evidence/]]: Check operator products, six literal primitive heads, exact functional identities, 21 ordinary-shift and six half-shift nonrelation boxes; normally under a minute. --quick keeps the heads through k=4 and the first half-shift box.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the
scope and remaining limitations. No independent review or solution of
L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 identifies the complete original word and head coefficients]].

The [executable evidence](evidence/_index.md) checks the stated finite
instances; the quantified theorem follows from the written argument.

## Roadmap

The stated result has no open proof step. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/supplier_and_derivative_repairs|source-arithmetic repairs]]
retain the separate cofinal content, specialized-value, and arbitrary-H1 gaps.
