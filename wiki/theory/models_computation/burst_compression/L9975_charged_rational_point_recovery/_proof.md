---
name: theory/models_computation/burst_compression/L9975_charged_rational_point_recovery/_proof
title: "Degree-preserving rational-point recovery with its denominator paid \u2014 argument"
desc: "Exact author argument, with its mathematical scope and controls."
tags: []
sources: []
created: 2026-10-29T05:10:00Z
updated: 2026-10-29T05:10:00Z
---

# Degree-preserving rational-point recovery with its denominator paid — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/coefficient_profiles/conventions|the fixed-word conventions]].

Let R_1,...,R_r be independent over Q(Y), integral polynomial rows of
degree <=D, and H_i their coefficient infinity heights. Set

    L=9Y-8, m=(r-1)D,
    P_*=r!(D+1)^(r-1) product_i H_i.

Choose an r-column minor B of the ambient row matrix whose nonzero
determinant p has least L-order h among all nonzero r-minors. Let
A=adj(B). Every coordinate of AR is a maximal minor, up to sign or
zero, so is divisible by L^h. Let A^{[h]} be its Taylor expansion about
q through degree h, with entries in Q[Y]. Define

    G=9^m A^{[h]} R / L^h.                              (T)

### Exactness, degree, and rank

Every cofactor has degree <=m. For the monomial Y^k,

    9^m Taylor_h(Y^k at q)
      = sum_(j=0)^min(h,k) binom(k,j) 8^(k-j) 9^(m-k) L^j.

This is integral since k<=m. Also A-A^{[h]} is divisible by
(Y-q)^(h+1), so the numerator in (T) is divisible by L^h over Q[Y].
Since L is primitive, Gauss division is exact over Z[Y]. All rows remain
in the original polynomial kernel. Their degrees are at most
D+min(m,h)-h<=D.

In the selected columns, the value at q of the quotient is a nonzero
scalar times I_r: AR has selected block pI_r, and the omitted Taylor
tail disappears after division by L^h and evaluation. Hence the
evaluations G_i(q) are independent. This works in the full ambient
polynomial kernel; it gives no automatic closure of a proper selected
module under division.

### Height

The height of every r-minor is at most P_*. Since p=L^h u with u integral,
its nonzero leading coefficient has magnitude at least 9^h. Thus

    h log2 9 <= log2 P_*.

For m>=1, the coefficient sum of Taylor_h(Y^k at q) is at most
(h+1)(2m)^h: bound binom(k,j) by m^j, q by 1, and 1+q by 2.
Summing at most m+1 monomials and then the r cofactor-row products gives

    max_i H(G_i)
      <= 9^m P_* (m+1)(h+1) max(1,2m)^h.                (H)

Division by L does not increase coefficient infinity norm. If s_j is a
largest coefficient of S, the coefficient 9s_j-8s_(j+1) of LS has
magnitude at least |s_j|. Iteration justifies using the same bound after
all h divisions. Formula (H) charges all input heights and does not
assert cheap lifts from a small quotient.

Combining (T)-(H) with L9974, for fixed r and fixed delta>0,

    log2 max H(G_i) <= (r-1)D log2 9+O(n(log n)^2),
    surplus >= [120-68log2 3-r(7/6+delta)log2 9]n^2
                 -O(n(log n)^2).

For r=2 the coefficient at delta=0 is 4.8260582809...; for r=3 it is
1.1278124459.... Thus, for example, delta=1/20 pays r=2 and r=3,
uniformly for every word at all sufficiently large n. Three rows allow
any fixed delta<0.1185950714.... This is a paid **point** supplier for
three directions. With r=n+1 the factor 9^(nD) is cubic in the
exponent and the argument is unpaid. A full paid point span of dimension n+1 is not proved.
