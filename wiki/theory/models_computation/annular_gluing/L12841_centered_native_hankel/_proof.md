---
name: theory/models_computation/annular_gluing/L12841_centered_native_hankel/_proof
title: "Centered native Hankel determinant bound: proof"
desc: "Exact author argument with the finite evidence and application limits kept separate."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Centered native Hankel determinant bound: proof

***

Let y_0=Y>0 and 8y_(i+1)=9y_i+e_i with e_i in {0,1}, all states integral.
For each supplied index, induction gives y_i<(Y+1)(9/8)^i. Set z_i=y_i+1/2.
Then

    z_(i+1)-(9/8)z_i=(e_i-1/2)/8,

of absolute value 1/16. Consider H_r^(s)(z)=det(z_(s+i+j))_(0<=i,j<r).
The corresponding integer y-matrix is changed by adding J/2. In the
multilinear determinant expansion, every term using two columns from J/2
vanishes, since those columns are equal. Thus 2H_r^(s)(z) is an integer.
This costs only one factor 2, not 2^r.

For i=r-1,...,1, subtract (9/8) times row i-1 from row i. The determinant is
unchanged. The top row has norm at most sqrt(r)(Y+1)(9/8)^(s+r-1); every
other row has norm sqrt(r)/16. Hadamard's inequality yields

    2|H_r^(s)(z)|
      <= 2 r^(r/2)(Y+1)(9/8)^(s+r-1)/16^(r-1).

If the right side is below one, integrality forces this minor to vanish.
This is a bound on one supplied minor, not eventual finite Hankel rank.
For r>=203, (9/8)sqrt(r)/16>=1, so the displayed bound cannot be below one
for a positive source. Positive shifts only increase it. The evidence checks
20480 same-source minors of orders 2 through 6 and the exact rational squares
of the source thresholds. General validity is the preceding determinant
argument, not the finite sample.
