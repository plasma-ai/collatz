---
name: theory/models_computation/fixed_source_rigidity/L11278_cheap_hankel_nonroot/_proof
title: "L11278: proof"
desc: "Author proof of a short carry-kernel row not vanishing at the ratio."
tags: []
sources: []
created: 2026-10-29T04:26:09Z
updated: 2026-10-29T04:26:09Z
---

# L11278: proof

***

Put lambda=p/q and map the box {0,...,H}^n through T. There are
(H+1)^n inputs and at most (MnH+1)^L images. Since H^2>Mn and n>=3L,
(H+1)^n>(MnH+1)^L. Two distinct inputs give an integral nonzero kernel
row A with ||A||_1<=nH=B.

If A(lambda)=0, the primitive polynomial qX-p divides A over Z[X]:
Gauss's lemma follows here by clearing a rational quotient and comparing
primitive contents. Write A=(qX-p)F and d=deg F. The reverse triangle
inequalities on its coefficients give

    ||A||_1 >= (p-q)||F||_1 + 2q|f_d| > ||F||_1.

Set h_j=sum_i f_i c_(i+j), 0<=j<=L. All entries are available because
deg F<=n-2. The L kernel equations imply q h_(j+1)=p h_j, so q^L divides
h_0. Since |h_0|<=M||F||_1<MB<q^L, h_0=0 and every h_j=0. Thus F,
padded with zeros, is again in the original kernel. Its degree and norm
decrease. Repeat until the remaining nonzero polynomial has no root at
lambda. Weighting its coefficient norm by lambda^(n-1) proves the bound.

For L>=1, n<=4L and H<=sqrt(4ML)+1, whence B<=8(M+1)L^2.
Consequently MB<q^L and B lambda^(3L)<=exp(theta L) hold eventually
whenever 3 log lambda<theta<log q. These are uniform word bounds, not
source-value bounds.
