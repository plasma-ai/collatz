---
name: theory/spine_potential/paid_excursion/L12943_eventual_polynomial_rank/_proof
title: "L12943: Proof"
desc: "Global rank of homogeneous survivor evaluations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L12943: Proof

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

Let V_d(K) be the space of eventual sequences obtained by evaluating homogeneous
degree-d polynomials in Y_n,...,Y_(n+K). the directional differentiation lemma makes D_a a well-defined map
V_d(K)->V_(d-1)(K). It is onto: in coordinates z_0 and
u_j=z_j-16^(-j)z_0, D_a is partial/partial z_0, and homogeneous polynomials
can be integrated over Q.

The K sequences u_j are linearly independent; otherwise Y would satisfy a
nonzero rational recurrence. First choose a tail on which every eventual
degree-d relation holds: their polynomial space is finite-dimensional, so
one can take the maximum starting point for a finite basis of those relations.
Choose K evaluation indices on that tail where the u_j value matrix is
invertible and change their rational basis to make that matrix the identity.
The dth powers of these K new forms are then independent even modulo eventual
equality, are killed by D_a, and lie in V_d(K). Induction from V_0 of
dimension1 therefore gives

    dim V_d(K) >= d K+1.                              (GR)

This is a global rank lower bound. It does not say that the first h+1 rows
have full rank, does not reach the quadratic number of monomials, and does
not prove K=O(sqrt(h)) source-nonzero existence. Those would be additional
claims. GR is not used to assert them.
