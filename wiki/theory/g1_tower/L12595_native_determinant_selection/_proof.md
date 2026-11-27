---
name: theory/g1_tower/L12595_native_determinant_selection/_proof
title: "Native determinant selection — proof"
desc: |
  A conic-defect argument turns a nonzero diagonal contact determinant into native source selection without asserting full evaluation rank.
tags: []
sources: []
created: 2026-10-30T12:15:00Z
updated: 2026-10-30T12:15:00Z
---

# Native determinant selection — proof

***

Put u=(1,F,F^2). The full order-N module over Q[z] is free with basis

    (z^N,0,0), (-F_<N,1,0), (-(F^2)_<N,0,1).

Its determinant is z^N. Use shifted degree
`deg_s(P)=max(deg P0,deg P1+1,deg P2+1)`.
Cancel any dependence of shifted leading coefficient vectors by polynomial row
operations, choosing a row of largest shifted degree among the dependence.
The sum of degrees strictly decreases, so this process ends in a row-reduced
basis b1,b2,b3, with degrees d1<=d2<=d3. Independence of its shifted leading
vectors gives predictable degree: a combination has shifted degree
max_j(deg a_j+d_j). It also gives

    d1+d2+d3=N+2=2m,  det[b1;b2;b3]=k z^N, k!=0.

Every d_j>=1: shifted degree zero would leave only a constant in column0,
which cannot have positive contact. The rational native lattice is exactly
the span of all z^a b_j with 0<=a<=m-1-d_j.

For any three native rows M, the adjugate identity and M*u=0 mod z^N imply
z^N divides det M, since u_0=1. The native column caps give

    det M=z^N d(z),  deg d<=m-3.

If d(rho)!=0, evaluation is invertible and some row is selected at every C.
Clearing row denominators supplies integral rows, without a price assertion.
This settles the case d3<=m-1.

Otherwise d3>=m and d1+d2<=m. Since d1>=1, d2<=m-1; b1,b2 are both
native and their evaluations are independent. Write w=b1 cross b2. Then

    deg w1<=m-2, deg w2,deg w3<=m-1,
    w2=w1 F mod z^N,  w3=w1 F^2 mod z^N.

The congruences follow from the vector triple-product identity and the two
contacts. If w1=0, their degree bounds force w2=w3=0, contrary to independence.
Moreover

    w1*w3-w2^2=h z^N

for a rational constant h: the expression vanishes modulo z^N and has
degree at most N. Its first term has degree below N.

If every native row were captured at C, the nonzero normal w(rho) would be
proportional to (1,-C,C^2). The displayed conic defect would vanish at rho,
so h=0. Its degree-N coefficient is minus the square of the degree-(m-1)
coefficient of w2. Consequently deg w2<=m-2. The nonzero pair (w1,w2)
would be a linear contact of order N with both degrees at most m-2. The
high rows of that relation are precisely T_m times the coefficients of w1.
This contradicts det T_m!=0 and proves the selection assertion.

For the rank assertion, an unbalanced basis above produces a nonzero kernel
vector w1 for the paired-contact matrix. Conversely any nonzero kernel q
produces

    w=(q,[qF]_<m,[qF^2]_<m)

with degree bounds (m-2,m-1,m-1). For every native b, w.b vanishes mod z^N
and has degree at most N-1, hence is identically zero. If w(rho)=0, divide
its coordinates by their common factor z-rho until evaluation is nonzero;
this preserves the congruences since z-rho is a unit modulo z^N. A nonzero
evaluation normal remains, so the point image cannot have rank three.
This proves both directions.

## Necessary distinctions

The ordinary start x0=27 has prefix F=z^2 mod z^4. At m3, T_3 is the identity
but the full native lattice has basis X^2,zX^2,X-z^2, and point rank two.
Thus nonzero T_m guarantees selection without guaranteeing rank three.
The conic defect of its normal (1,z^2,0) is -z^4.

For the native cycle F=1/(1-2z), C=3, m3, the form
`3+4z+4z^2-4X+X^2` has contact4, original integer I_3=256 and norm112/9.
At m>=4, multiplication of any native contact by (1-2z)^2 gives a polynomial
of degree at most m+1<2m-2, hence an identity; every native form is then
captured at C3. Singular T_m alone does not prove capture. No cofinal H1
normality or affordable integer lift is asserted.
