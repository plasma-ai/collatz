---
name: theory/spine_potential/L10499_ge_affine_cofactor_certificate/_proof
title: "Affine cofactors and their complete height bound: proof"
desc: "A determinant supplies an exact coset escape condition, while its general size bound fails at large fitted length."
tags: []
sources: []
created: 2026-10-28T16:55:00Z
updated: 2026-10-28T16:55:00Z
---

# Affine cofactors and their complete height bound: proof

Take the residual matrix at the stated start $n$, namely
$A[j,i]=\epsilon_{n+j+i}$. Laplace expansion against any of its first $s$ rows gives zero,
because replacing the final row by that row repeats a row. Expansion
against the final row gives $P(1)=\det M$. Every coefficient is a
determinant of an $s$-square binary matrix $B$. Border $B$ by a row
and column of ones and put $1-2B$ in the lower-right block. Row
subtraction gives determinant $(-2)^s\det B$, while the bordered
matrix has entries $\pm1$. Hadamard's inequality gives
$$|\det B|\le(s+1)^{(s+1)/2}/2^s=D_s.$$

The distinct selected indices are at most $d$, so
$$|P(\rho)|\le D_s\sum_{i=0}^d\rho^i
 <D_s\frac{\rho^{d+1}}{\rho-1},\qquad E(P)\le(s+1)D_s.$$
If the determinant is nonzero modulo 115, [[theory/spine_potential/L10493_ge_finite_nonvanishing/_index|L10493]]
certifies $Y_n\ne0$ and $q^s\mid Y_n$. The displayed sufficient
inequality is the complete real upper bound from those estimates.
The exact coefficients and the mixed-congruence multiplier can give
a better bound; neither is assumed to attain this worst-case size.

To test whether the general bound alone can pay an arbitrary fixed
source, put $n=0,d=s$ and even discard its positive $(s+1)$ term.
The optimistic source ceiling is
$$\frac{q^s(\rho-1)}{D_s\rho^{s+1}}.$$
Its binary logarithm equals
$$s(\log_2q+1-\log_2\rho)-\frac{s+1}{2}\log_2(s+1)
 +\log_2(\rho-1)-\log_2\rho,$$
which tends to $-\infty$. Increasing $d$ or $n$ only lowers this
ceiling. Thus this general bound cannot handle arbitrarily large
source height by increasing $s$. It is not a lower bound on actual
cofactors and does not disprove a source-specific small-minor supplier.


## Verification record

Author-recorded complete argument. The linked finite evidence checks the stated examples and algebraic specializations. It supplies no independent review of the general proof and no standing for GE_bin. No external theorem is imported as an unproved arithmetic stopping premise.
