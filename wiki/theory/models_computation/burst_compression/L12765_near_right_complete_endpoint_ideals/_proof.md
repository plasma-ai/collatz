---
name: theory/models_computation/burst_compression/L12765_near_right_complete_endpoint_ideals/_proof
title: "Exact complete ideals at a near-right defect — proof"
desc: "Complete author-recorded argument at the stated scope."
tags: []
sources: []
created: "2026-10-30T11:40:00Z"
updated: 2026-10-30T11:58:25Z
---

# Exact complete ideals at a near-right defect — proof

***

Use [the statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/native_sections/conventions|the full conventions]].

## Nonnative proof

Work over R=Z[1/6]. Unit row and column scalings take the normalized
matrix to the Vandermonde V_(j,k)=x_k^j, 0<=j<n, x_k=q^(-k), except for
three entries. Column zero is changed by

    (q-1)(e_(n-2)+e_(n-1)),

and column one is changed by

    (q-1)x_1^(n-1)e_(n-1).

All columns 2,...,2n are unchanged. This follows directly from the
condition M+j+1-k>=9n-1 for the cumulative bit to equal one.

Use the monic Newton row polynomials

    N_j(X)=product_(s=2)^(j+1)(X-x_s),   0<=j<n.

Their coefficient matrix is unimodular over R. The image L of columns
2,...,2n in these coordinates is exactly diag(D_0,...,D_(n-1))R^n,
where D_j=product_(r=1)^j(9^r-8^r). To see both inclusions, N_j(x_k)/D_j
is a Laurent q-binomial polynomial for every k>=2, while the first n
consecutive nodes give a triangular normalized matrix with unit diagonal.
The unchanged columns V_0 and V_1 also belong to L: their Newton values
are unit multiples of D_j times, respectively,
(1-q^(j+1))/(1-q) and 1.

The row transformation fixes e_(n-1) and maps e_(n-2) to e_(n-2) plus
a multiple of e_(n-1). Since q-1=-1/9 is a unit in R, adjoining the
changed column one kills precisely the last diagonal cyclic factor.
Adjoining the changed column zero then kills the penultimate factor.
The three image quotients are therefore

    delete 0,1: direct_sum_(j=0)^(n-1) R/(D_j),
    delete 0:   direct_sum_(j=0)^(n-2) R/(D_j),
    full:       direct_sum_(j=0)^(n-3) R/(D_j).

Their index ratios give the asserted nonnative parts of g_1 and g_0,
including every multiplicity.

## Native and binary factors

All three matrices contain the even deletion columns 2,4,...,2n, whose
minor is a binary unit by L12762. Thus both ideals are odd.

The full native index is a unit. For deletion zero, the odd-column minor
has native exponent 2 sum_a epsilon_(9n-3a-1)=0: none of those positions
equals 9n-2. Thus g_0 has no native factor.

After deleting both zero and one, the row a=0 (i=n) is divisible by 9.
Divide just that row by 9 and take columns

    2,3,4,6,...,2n-2.

In row order a=0,...,n-1 this minor is upper triangular modulo 3 with
unit diagonal. For n=2 the list is just 2,3. Indeed the first row has its
unique unit at column 2, the next row uses column 3, and the later rows
use their usual even native pivots; all relevant later cumulative bits
are zero. Hence the full index after deleting 0,1 has native valuation
exactly 2. This supplies the single factor 9 in g_1.

Finally w_1=n-1 and theta_1=9^(-(n-1))q^(8n)z. Substituting the two
ideals yields the displayed relative projection formula. It explains the
retained n12 and n24 absolute-radius examples without promoting a
projection lower bound to a covering-radius upper bound.

The argument is specifically ternary: q-1 is a unit of Z[1/6]. One
cannot transfer this quotient description to native five, where 25-8=17.
L12764 has a separately rebuilt native-five control with negative original credit.
