---
name: theory/models_computation/L11193_finite_ternary_separation/_proof
title: "Proof: Exact finite separation from the ternary zero container"
desc: "Complete lattice bases and rational Gram bounds certify sixteen strict separations; four positive-integer controls have exact zero balls."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-31T22:10:48Z
---

# Proof: Exact finite separation from the ternary zero container

***

For each case the retained nonzero vector b belongs to Gamma. A
retained integral basis B is checked to lie in Gamma3. The checker
reconstructs the saturated kernel Gamma by an integer Hermite normal
form. Projection onto the last d+1-n coordinates is nonsingular:
the first n columns of the defining matrix are nonsingular by
[[theory/models_computation/L13280_quadratic_source_full_spark/_index|L13280's nonzero leftmost pivot minor]].
The ratio of the two projected absolute determinants is
3^(D3+3). Together with membership and
[[theory/models_computation/L11192_ternary_integer_zero_container/_index|the exact container index]],
this proves that B is a basis of the entire container.

Set e_j=ceil(log_2 W_j), decided by rational comparison, and multiply
coordinate j of B by 2^e_j. Let d_i be the exact squared Gram--Schmidt
lengths of this integer basis. For a nonzero integral combination,
its last nonzero coefficient has absolute value at least one;
projection onto that orthogonal basis vector gives squared Euclidean
length at least min_i d_i. Since 2^e_j<2W_j,

```text
||W x||_infinity^2 >= min_i d_i/[4(d+1)]   (0 != x in Gamma3).
```

In all sixteen source cases the right side is strictly greater than
||W b||_infinity^2. Hence the actual first minima are strictly
separated without asserting that b or any basis vector is shortest.
All kernel equations and bounds use only the retained prefix.
The dyadic tail-conductor proof is uniform in its continuation.

For a control with the one fixed original M, set
C_M=sum_j|27M+35+cH_(J+j)| and X=||W b||. Direct exact comparisons
at n=12 give

```text
3^D3 C_M X < 2^(nu+11).
```

For any kernel vector of norm at most X, its original value Z obeys
|Z|<=C_M X and v2(Z)>=nu+11. Its only odd denominator divides
3^D3. Therefore 3^D3 Z, if nonzero, is an integer divisible by
2^(nu+11), contradicting the displayed strict inequality. All such
vectors are zero forms. Since the actual first minimum is at most X,
it is attained inside Gamma3, which proves equality of minima.
The checker uses the full heads of the profile, PF, large-twist and
least-twist controls; it never substitutes the true source for a control.

The true Thue witnesses have the following exact original-price
statistics. H is the bit length of max(|a|,|b|), and K is the paid
conductor lower bound from L11192.

| n | K | H | K-H |
| --- | --- | --- | --- |
| 6 | 4909 | 4744 | 165 |
| 8 | 8715 | 8415 | 300 |
| 10 | 13199 | 12707 | 492 |
| 12 | 17967 | 17231 | 736 |
| 14 | 24766 | 23745 | 1021 |
| 16 | 31976 | 30636 | 1340 |

All four n=12 control zero forms have primitive pair (1,-1895)
up to sign. Their apparent conductor-minus-height difference is
not an exclusion range: their value is zero.
