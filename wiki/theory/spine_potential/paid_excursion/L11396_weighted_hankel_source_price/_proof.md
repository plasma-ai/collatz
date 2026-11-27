---
name: theory/spine_potential/paid_excursion/L11396_weighted_hankel_source_price/_proof
title: "L11396: Proof"
desc: "A delayed integer right inverse pays a linear weighted cost at the unchanged positive original."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11396: Proof

***

Set t=K+tau, y_i=e_(t+i) and b=-B y. Then

    C e_(t+i)+sum_(j<K)b_j e_(j+1+i)=0, 0<=i<h.

Let S=C Z_t+sum_j b_j Z_(j+1). Iterating the actual recurrence h
steps at each selected position and canceling all carry terms gives
q^h S'=p^h S, with S' an integer combination of actual endpoints.
Coprimality implies q^h divides S. This is the specialized window
identity of L11390; it uses the full endpoint t+h.

Write W=sum_j |b_j| beta^(t-j-1). Positive growth gives
Z_(j+1)<=beta^(t-j-1)Z_t, so

    (C-W)Z_t<=S<=(C+W)Z_t.

Since y is binary, W<=beta^tau V<C and S>0. The same original obeys
Z_s<=(Z_0+1)rho^s-1, by the recurrence and e_s<=1. Therefore

    q^h<=S<2C(Z_0+1)rho^(K+tau).

If tau=1, rho^tau<=rho Lambda/C is immediate. Otherwise minimality
gives beta^(tau-1)V>=C and hence rho^tau<=rho V/C. In both cases

    q^h<2rho(Z_0+1)Lambda rho^K,

which is the stated bound. The rational weights never replace the
integer clearing factor C.

For the polynomial form put D=t-1, Q=C+sum_j b_j z^(t-1-j), and let
P be QF through degree D. Each coefficient uses
pZ_0+(p-q)sum_(i<s)e_i beta^i=p beta^s Z_s, giving exactly

    p^(t-1)[pZ_0 Q(beta)+(p-q)P(beta)]=q^t S.

Thus q^h divisibility of S is precisely the complete q^(t+h)
polynomial divisibility. No first-one condition or separate sign for P
is needed.

There is a useful unweighted corollary. Put G=C+sum|B_ji| and instead
choose tau=ceil(log(4G/C)/log rho), with full admission to the resulting
endpoint. Then W<=C/4, S<=(5C/4)Z_t, and rho^tau<4rho G/C, so

    G>q^h beta^K/[5rho(Z_0+1)].

This is linear in G. A bound using G^2/C would unnecessarily overpay the
real evaluation. At K=2h the critical factor is q^3/p^2. It is greater
than one for the three native-three rows and less than one for (3,2)
and (25,8). Since Lambda>=1, this width cannot exclude those positive
controls. Negative fixed controls fail the positive-state hypothesis.
