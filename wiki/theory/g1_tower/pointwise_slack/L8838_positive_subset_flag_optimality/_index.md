---
name: theory/g1_tower/pointwise_slack/L8838_positive_subset_flag_optimality
desc: |
  Independent positive subset-sum bases cannot improve the chain row arithmetic product.
tags: []
sources: []
id: L8838
statement: |
  Let a path of n>=1 edges have positive integer banks m_i and tolls C_i
  prime to six, m_0=M, integer D_i,K_i>=1, and
  2^K_i m_(i+1)=3^D_i m_i+C_i. Put B_j=sum_(i<j)K_i and E_j=sum_(i<j)D_i.
  Choose separately at infinity, two, and three an invertible
  (n+1)-by-(n+1) zero-one coefficient matrix, and let L_(v,l) be its
  row forms in the leaves x_0=3^E_n M and
  x_(i+1)=2^B_i 3^(E_n-E_(i+1)) C_i. Then
  prod_l L_(infinity,l) * 2^(-sum_l v2(L_(2,l)))
  *3^(-sum_l v3(L_(3,l))) >= M prod_i C_i / 2^B_n.
  Equality is attained by coordinate forms at infinity and three and
  the full prefix-sum flag at two.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# theory/g1_tower/pointwise_slack/L8838_positive_subset_flag_optimality

[[theory/g1_tower/pointwise_slack/_index|..]]

[[theory/g1_tower/pointwise_slack/L8838_positive_subset_flag_optimality/_proof|_proof]]: Complete author-recorded argument for L8838.

***

## Statement and standing

The [_proof.md](_proof.md) covers all independent positive subset-sum
bases, not only a finite collection of flags. It is author-recorded,
tier 0. It does not bound signed real cancellations, nonlinear forms,
or the constants for exceptional subspaces.

[[research/spine_potential/pointwise_slack/failures|The flat-estimate
discussion]] explains why extracting a different positive flag does
not resolve the uniform-dimensional gap.

## How to verify

Read the rank and positivity proof. The shared
[[theory/g1_tower/pointwise_slack/evidence/_index|evidence]] supplies
finite exact controls, including bounded signed coefficients only
for the separate dyadic observation in the proof.

## Roadmap

No mathematical obligation remains for the stated positive class.
A signed replacement must pay its coefficient heights and real
cancellations; it is not excluded by this result.
