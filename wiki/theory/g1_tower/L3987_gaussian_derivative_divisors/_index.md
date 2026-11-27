---
name: theory/g1_tower/L3987_gaussian_derivative_divisors
desc: "Exact Newton divisors isolate the residual content and full price of critical Hasse derivatives."
tags: []
sources: []
id: L3987
statement: |
  Let R=Z[1/6], lambda=3^32/2^40 and G_ij=lambda^(ij), 0<=i,j<N.
  For 0<=r<=N the ideal of r-minors of G is F_r R, where
  F_r=product_(d=1)^(r-1)(3^(32d)-2^(40d))^(r-d) and F_0=F_1=1.
  Consequently F_r divides every coefficient of the r-th Hasse derivative
  of det(XG+B) over R for every B over R. For the complete critical
  pencil and full primitive normalization defined in the proof,
  E_(N,r)=C6*g6/F_r is a positive integer and divides
  binom(N,r)_6*F_N/F_r. At any nonzero source value its exact primitive
  gain is V_(N,r)-L_N+g3 log2(3)+log2(F_r E_(N,r))
  -log2 binom(N,r)-J_(N,r), with all quantities defined in the proof.
  On the negative-root family of L3983, N-r<J_(N,r)<2(N-r) for r<N.
  No all-order residual-content estimate is asserted.
status: proved
tier: 0
depends_on: [L3969, L3983]
created: 2026-10-29T05:13:09Z
updated: 2026-10-29T05:27:10Z
---

# theory/g1_tower/L3987_gaussian_derivative_divisors

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3987_gaussian_derivative_divisors/_proof|_proof]]: Exact Newton divisors isolate the residual content and full price of critical Hasse derivatives.

[[theory/g1_tower/L3987_gaussian_derivative_divisors/evidence/_index|evidence/]]: Rebuild N=4,6,10,18, every Hasse derivative, full gcds, two literal cutoffs, discriminants, and Newton minors; about one minute. --quick uses N=4,6 and Newton orders through four.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) states the
scope and remaining limitations. No independent review or solution of
L527 is asserted.

**Dependency roles.** [[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 supplies the complete original heads]]. [[theory/g1_tower/L3983_cofinal_critical_faces/_index|L3983 supplies the cofinal negative-root family and its norm comparison]].

The [executable evidence](evidence/_index.md) checks the stated finite
instances; the quantified theorem follows from the written argument.

## Roadmap

The stated result has no open proof step. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/supplier_and_derivative_repairs|source-arithmetic repairs]]
retain the separate cofinal content, specialized-value, and arbitrary-H1 gaps.
