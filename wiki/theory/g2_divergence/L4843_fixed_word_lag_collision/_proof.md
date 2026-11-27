---
name: theory/g2_divergence/L4843_fixed_word_lag_collision/_proof
title: "Proof of L4843"
desc: "Author proof of L4843: Every equal lag displacement is an affine integer equation with odd nonzero determinant; this gives a span-dependent size bound without a logarithmic mass converse."
tags: []
sources: []
created: 2026-10-28T00:47:37Z
updated: 2026-10-28T00:47:37Z
---

# Proof of L4843

***

For a length-m block with e odd steps at offsets j_0<...<j_(e-1),
iteration gives

    2^m T^m(x)=a^e x+c_m,
    c_m=c sum_(i<e)a^(e-1-i)2^j_i.

Since j_i<=m-e+i,

    |c_m|<=2^(m-e)(a^e-2^e)/(a-2)<=a^m.

Equate the two displacements using their length-h affine formulas and
substitute x_(t+g)=(a^(e_g) x_t+c_g)/2^g. Multiplication by 2^(g+h)
and collection of x_t give exactly x_t D=Num, reversibly. The first
three terms of D are even and the fourth is odd, so |D|>=1.
The affine bounds give |Num|<=4(2a)^(g+h), a deliberately loose bound.
If x_t>0, the collision equation bounds it by |Num|.

For the last clause follow the pair of states at t+j,t+h+j for 0<=j<=g.
If their parities always agree before the terminal pair, their nonzero
difference is multiplied by a^e/2^g. This cannot equal one, since a is
odd and g>=1. Equal initial and terminal displacements therefore require
an opposite-parity step.

The concrete positive ternary witness at source 27,t29,g26,h5 is
(566,479,122,35), with common displacement-87. At
source 2430,t7,g73,h2 it is (13850,10388,4616,1154), with displacement-3462.
They rule out a small universal state ceiling suggested by small examples.
They do not establish a cofinal collision supply or an analytic method
exclusion. The necessary collision price supplied by L4823 has no converse
proved by this integer equation.
