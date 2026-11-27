---
name: theory/spine_potential/paid_excursion/L12942_nonrational_survivor_powers/_proof
title: "L12942: Proof"
desc: "All normalized survivor powers are nonrational."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L12942: Proof

***

For shortcut T(x)=x/2 at even x and (3x+1)/2 at odd x, fix one
positive integer m. Put X_n=T^(4n)(m), O_n equal to the number of odd steps
before time 4n, p_n=3^(O_(n+1)-O_n), and

    16X_(n+1)=p_n X_n+b_n,  Y_n=X_n/3^O_n,  g_n=b_n/3^O_(n+1).

The full linear carry matrix at height h and width K has raw entries

    Araw_(i,j)=b_(i+j)3^(O_(i+K+1)+O_j-O_(i+j+1)), i<h, j<=K.

Dividing each row by its full nonzero integer gcd gives A(h,K); a zero row
remains zero. These equations are equivalent to sum_j c_j3^O_j g_(i+j)=0.
The original linear value is phi(c)=sum_j c_jX_j, with endpoint X_(h+K).

The coefficient stopping time sigma(m) is the first u>=1 with 3^o_u<2^u.
A positive coefficient survivor means sigma(m)=infinity. Every local word,
state and endpoint below belongs to this same original.

Suppose E_n=Y_n^d had an eventual rational recurrence

    sum_(j=0)^s u_j Y_(n+j)^d=0, with some u_j!=0.

Apply ZD d-1 times to P=sum u_j z_j^d. It gives the nonzero linear recurrence

    sum_j u_j 16^(-(d-1)j) Y_(n+j)=0 eventually.

This would make Y rational, contrary to L11424. Therefore every series
sum_n Y_n^d z^n is nonrational on a positive coefficient survivor.

For d=2, the scalar sequence E has unbounded nonsingular leading Hankel
indices by the same first-residual argument as L11425. At such h, use only
the diagonal quadratic monomials X_j^2, 0<=j<=h. The row transformation
256E_(i+1)-E_i has nonzero determinant with the original E row. Clearing
the odd denominators gives a nonzero-source integer quadratic relation at
K=h. Thus unbounded diagonal nonzero existence is PROVED for the quadratic
repair. It does not prove its height rate or a sublinear width.
The generic normal-index argument is as follows. At a nonsingular
leading r by r Hankel matrix of a nonrational sequence E, fit an order-r
recurrence to the first r equations. Let s>=r be its first nonzero residual.
Column elimination in the leading (s+1) by (s+1) matrix gives its determinant
as the old determinant times the residual to power s+1-r, with sign
(-1)^((s+1-r)(s-r)/2). It is nonzero. Starting at E_0=m^d!=0 gives unbounded
normal indices. For d=2 the augmented rows E and 256 shift(E)-E are an
invertible lower-bidiagonal transformation of these Hankel rows. Column
weights 3^(2O_j) and odd row clearings preserve nonvanishing. The integer
kernel therefore has a direction of nonzero original value, with no bound
on its height.
