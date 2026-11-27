---
name: theory/g1_tower/pointwise_slack/L8838_positive_subset_flag_optimality/_proof
desc: |
  Complete author-recorded argument for L8838.
tags: []
sources: []
created: 2026-10-28T02:39:59Z
updated: 2026-10-28T02:39:59Z
---

# theory/g1_tower/pointwise_slack/L8838_positive_subset_flag_optimality/_proof

***

Let S_j=x_0+...+x_j. The path identity gives v2(S_j)=B_j, with B_j
strictly increasing. For any coefficient row a,

```text
sum_i a_i x_i = sum_(j<n)(a_j-a_(j+1)) S_j + a_n S_n.       (1)
```

If a is zero-one, its first nonzero coefficient in (1) is either 1
or -1. Its summand has strictly smaller binary valuation than all
later summands, so the form has valuation B_q, where q is that first
nonzero index. For n+1 independent rows, the transformed rows in the
S basis are independent. The subspace with first q coordinates zero
has dimension n+1-q. Sorting the first-nonzero indices therefore gives
q_i<=i, and hence sum v2(form)<=sum_(j=0)^n B_j. Prefix sums attain
equality.

The ternary exponents of the leaves are distinct. The largest-index
selected leaf has the unique least exponent in any positive subset.
The same dimension argument, ordering coordinates by increasing
ternary valuation, gives sum v3(form)<=sum_i v3(x_i). Coordinates
attain equality.

An invertible zero-one matrix has a nonzero permutation term in its
determinant. In each row its positive sum is at least the leaf
matched by that permutation. Multiplying gives product of row sums
at least product of all leaves. Coordinates attain equality.

Apply the three bounds to the three independently chosen matrices.
The real product of leaves has binary factor
2^(sum_(i<n) B_i); the prefix flag contributes
2^(-sum_(j<=n) B_j), leaving 2^(-B_n). All ternary factors cancel.
The outside factors remaining are exactly M and the C_i. This proves
the statement and its equality case.

For comparison, if integer coefficients satisfy |a_i|<=H and
2H<2^min K_i, the first nonzero coefficient b_q in (1) has
v2(b_q)<min K_i, so v2(form)=B_q+v2(b_q). Independent rows then give
sum v2(form)<=sum B_j+(n+1)log2(2H). This is a dyadic bound only;
the real positive-product argument does not apply to signed forms.

**Verification record.** Complete author argument with supplemental
exact finite controls; no independent review or formal proof is claimed.
