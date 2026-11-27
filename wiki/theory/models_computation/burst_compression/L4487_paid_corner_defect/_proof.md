---
name: theory/models_computation/burst_compression/L4487_paid_corner_defect/_proof
title: "A fully paid corner-defect relation: proof"
desc: "A Gaussian factor and one exact residual equation repair a parity obstruction with quadratic height."
tags: []
sources: []
created: 2026-10-28T08:15:24Z
updated: 2026-10-28T08:15:24Z
---

# A fully paid corner-defect relation: proof

***

Put $S_0=n(n-1)/2$ and define

$$P(X)=\prod_{i=1}^{n-1}(X-q^{-i}),\quad
 U(Y)=\prod_{j=1}^{n-1}(1-Y^j),$$

$$A=U(q),\qquad
 B=-q^n[U(q)+(-1)^{n-1}(q-1)q^{S_0}].$$

Define a rational vector by

$$\sum_k r_kq^{k(k+1)/2}X^k=X^cP(X)(A+BX),$$

then clear all denominators and divide the complete integer gcd. The vector
is nonzero and supported on $c,\ldots,d$.

On this support the one bit changes only the last-row, first-column entry
of the Gaussian matrix, by a factor $q$. The first $n-1$ rows vanish at
the displayed roots. After removing $q^{-nc}$ the remaining equation is

$$[P(q^{-n})+(q-1)P(0)]A+q^{-n}P(q^{-n})B=0.$$

The identities $P(q^{-n})=q^{-n(n-1)}U(q)$ and
$P(0)=(-1)^{n-1}q^{-S_0}$ prove this equation. The first $n$ columns form
a two-adically maximal pivot. Thus on this rank-one kernel its primitive
integer generator has free coordinate $r_d$ odd: the rational graph over
$\mathbb Z_{(2)}$ has an odd common denominator. [[theory/models_computation/burst_compression/L4486_terminal_block_parity/_index|The terminal-block parity theorem]] gives zero excess.

The Laurent coefficients of $P(X)(A+BX)$ have exponents in
$[-S_0,S_0+n+1]$ and total coefficient $\ell^1$ norm at most $2^{2n}$.
Multiplication of the whole vector by $q^{S_0+d(d+1)/2}$ turns each
coordinate into an integer polynomial in $q$, of degree at most

$$2S_0+n+1+\frac{d(d+1)-c(c+1)}2\le2n^2+2n+1=L.$$

Clearing $9^L$ gives integral coordinate height at most $2^{2n}9^L$.
Passing to the primitive generator can only decrease it. The comparison
with $R_n$ follows from $\log_2 9<4$, with exponent margin greater than
$12n^2-10n>0$.

This is a uniform local family, not a claim that any given infinite word
has cofinally many such windows. Nor does the formula extract a window
from a positive integer orbit.
