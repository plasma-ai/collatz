---
name: theory/models_computation/burst_compression/L12719_coarse_first_cutoff_original_window/_refutation
title: "A coarse first-cutoff original window is not universal \u2014 argument"
desc: "An exact order-twelve saturated lattice misses the coarse determinant window although it has paid original pairs."
tags: []
sources: []
created: 2026-10-29T19:15:00Z
updated: 2026-10-29T19:15:00Z
---

# A coarse first-cutoff original window is not universal — argument

***

Use the [statement](_index.md) and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/joint_boundaries/conventions|the literal fixed-word profile conventions]].

Take n=12 and epsilon_j=1 exactly for 7n<=j<9n; all other prefix
bits are zero. The local word is 0^(n-1)1^(2n). Define

    R0_m=(-1)^m Y^(n^2+m)[n,m]_Y, 0<=m<=n,
    R1_(1+m)=(-1)^m Y^(n^2)[n,m]_Y, 0<=m<=n,

with other coordinates zero. The Gaussian product identity verifies all n
equations. Their shifted degrees are 1 and 3-n. At n=12 the full literal
coefficient matrices at t=0 and t=1 have nullities at most 10 and 12 over
Q: exact ranks modulo 2^61-1 give these upper bounds. Matching independent
rows are Y^j R1 for 0<=j<=9 at t=0, and

    R0, R1, Y R1, ..., Y^10 R1

at t=1. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/positive_burst_compression/no33_arithmetic/real_gap_selection/original_images/evidence/_index|the exact executable evidence]] reconstructs the complete matrices and both comparisons.
The dimension increment is two, whereas the displayed t=0 span has
point rank one. Hence mu_2=1.

These twelve rows are a saturated Z-basis of L_1. In an integral row
from their rational span, coordinate zero and R0_0=Y^(n^2) force the
coefficient of R0 to be integral. After subtracting it, coordinate one
and R1_1=Y^(n^2) force all coefficients of the polynomial multiplying
R1 to be integral. No rational nullspace is being substituted for L_1.

The Gaussian identity also gives

    Delta(R0,R1)=(-1)^n Y^(2n^2) product_(a=1)^n(1-Y^a).

Every boundary determinant with k_0=0 is this polynomial times an
integer polynomial. Since v2(q)=3 and each 1-q^a is a two-adic unit,
its least possible valuation excess above 3(o_0+omega) is

    6n^2-3(n^2+(n-1)(n-2)/2)=3(n^2+3n-2)/2=267.

Here omega=55 and 21n=252. Multiplication by an integral polynomial
cannot reduce that valuation. For k_0>0, both rows are polynomial
multiples of R1, so their boundary determinant is identically zero.
This refutes every allowed k_0 at this exact cutoff.

The counterexample does not refute affordable original directions.
The complete original determinant of R0,R1 has valuation 19087, and the
exact native-three strict surpluses are 2760 and 2735. The fully charged
native-five surpluses are -4447 and -4328. The row-specific certificate in
[[theory/models_computation/burst_compression/L12720_row_valuation_original_certificate/_index|L12720]] explains why the coarse window loses useful information.
