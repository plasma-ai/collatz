---
name: research/models_computation/annular_gluing/finite_horizon/reset_family
title: "A repeated affine word with constant pair depths"
desc: "Positive integer lifts repeat a growing word with unchanged joint pair valuations; their prescribed prefixes remain inside the finite horizon."
tags: []
sources: []
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T10:35:53Z
---

# A repeated affine word with constant pair depths

***

This is a stress test for the
[[research/models_computation/annular_gluing/finite_horizon/_index|full-address gluing construction]],
not a cumulative payment estimate. Its assertions follow by exact affine
calculation below and have author-recorded standing.

Let the burst unit be \(v\), so the actual odd integer is \(n=4v-1\).
The valuation word

\[
(1,2,1,1,2,1,2,1,1,1,2)
\]

has length 11 and total valuation 15. Its affine carry gives

\[
S^{11}(n)=\frac{3^{11}n+327623}{2^{15}},\qquad
F(v)=\frac{3^{11}v+45811}{2^{15}}.
\]

Its fixed unit center is \(c=-45811/144379\); the corresponding odd
center is \(4c-1=-327623/144379\). For \(h\ge3\), put

\[
P_h(v)=(9\cdot3^h-16\cdot2^h)v+3^h+2\cdot2^h.
\]

The determinant of \(P_h,P_g\), for \(h>g\ge3\), is
\(34(3^h2^g-3^g2^h)\), with \((v_2,v_3)=(g+1,g)\).
At \(c\), the pair \((v_2(P_h(c)),v_3(P_h(c)))\) is \((11,3)\) for
\(h=3\), \((4,9)\) for \(h=4\), and \((4,4)\) for every \(h\ge5\).
Indeed

\[
144379P_h(c)=-267920\cdot3^h+1021734\cdot2^h,
\]

with coefficient valuations \((4,0)\) and \((1,4)\). For \(h\ge5\),
the smaller valuations of the two summands are distinct at each prime;
the values at 3 and 4 are direct integer calculations.

For \(r\ge1\), choose the least positive solution of

\[
144379v+45811\equiv0\pmod{2^{15r+12}3^{10}}.
\]

The denominator is a unit at both primes and the solution is odd.
The rational center follows the displayed word exactly. Matching it
through \(15r+12\) binary bits makes the positive integer follow \(r\)
repetitions exactly. At word boundaries,

\[
v_j-c=(3^{11}/2^{15})^j(v-c).
\]

The binary matching depth remains at least 12 through \(j=r\), and
the ternary depth at least 10. Every coefficient of \(v\) in \(P_h\)
is a unit at both primes. Those precisions exceed every listed center
valuation, so the entire pair-depth vector stays constant. Nevertheless
\(F(v)>v\) for positive \(v\). A strict rank based only on that vector
cannot pay these transitions.

For the finite-horizon construction, this repetition has another cost.
The positive number \(144379v+45811\) is at least the stated modulus.
It follows that \(n=4v-1>2^{15r}\). One uniform exact certificate for the
last comparison, after dropping the positive multiple factor, is

\[
(4\cdot2^{12}3^{10}-144379)2^{15}>144379+4\cdot45811.
\]

Hence \(H_8(n)\ge120r\), while the prescribed repeated word consumes
only \(15r\) valuation bits. The constant pair-depth vector alone does
not force a finite-horizon defect.

The exact tests \(r=1,2,4,8,16\) check every prescribed odd step and word
boundary, and the pair depths for \(3\le h\le16\). Initial horizons
are respectively 348, 464, 711, 1195, 2150. Every step of these tested
prefixes, and their last boundaries, has \(X_8=0\). Thus these samples
do not test the positive-defect antecedent of \(G3\) or \(Q_8\).
No uniform vanishing assertion is made for all \(r\) or for later tails.
