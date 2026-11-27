---
name: theory/spine_potential/paid_excursion/L11395_unbounded_hankel_normal_indices/_proof
title: "L11395: Proof"
desc: "Aperiodicity supplies unbounded nonsingular leading Hankel matrices and delayed normalization, without a height estimate."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11395: Proof

***

There is a first nonzero a_t. The matrix H_(t+1) is zero before its
reverse diagonal and one on that diagonal, so its determinant is nonzero.
Suppose det H_r is nonzero. Solve over the rationals

    a_(r+i)=sum_(j<r)c_j a_(i+j), 0<=i<r,

and define d_s=a_(r+s)-sum_(j<r)c_j a_(s+j). The first r residuals
vanish. If every residual vanished, the next symbol would be determined
by the preceding r binary symbols. A repeated state among finitely many
binary r-tuples would force eventual periodicity. Hence the first s>=r
with d_s!=0 exists.

In H_(s+1), replace column j by column j minus
sum_(t<r)c_t column(j-r+t), in descending order j=s,...,r.
Descending order preserves the columns being used. The top-right block
is zero, since its residual indices are below s. The bottom-right block,
of size k=s+1-r, has entries d_(r+i+j), 0<=i,j<k. Its entries before
the reverse diagonal vanish and the reverse diagonal is d_s. Therefore

    det H_(s+1)=(-1)^(k(k-1)/2) det H_r d_s^k !=0.

Every nonzero normal index has a larger one, proving unboundedness.

For the polynomial consequence choose h with det H_h!=0 and n=h+1.
The n-1 equations at degrees 3n+1,...,4n-1 for the coefficients of
Q=C+sum_(j=n..3n)q_j z^j have, after reversing the nonconstant columns,
the matrix A=(e_(i+j+1)) with h rows and 2n+1 columns. Its first h
columns are H_h. An adjugate gives an integer right inverse after the
positive clearing factor C=|det H_h|. Apply it to the actual target
(e_(3n+1+i))_(0<=i<h), with the required negative sign, and let P be
the part of QF through degree 3n. This proves the claimed order.

The adjugate bound is only of order exp((h/2)log h+O(log h)); it is
not the required subcritical exponential height estimate. This proof
also does not make normalization valid at every horizon.
