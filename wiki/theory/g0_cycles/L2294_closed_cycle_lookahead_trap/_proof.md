---
name: theory/g0_cycles/L2294_closed_cycle_lookahead_trap/_proof
desc: "Seven disjoint zero relations force unit normalizers, and a uniform size bound excludes every one- or two-step short certificate."
tags: []
sources: []
created: 2026-10-26T23:40:00Z
updated: 2026-10-26T23:40:00Z
---

# theory/g0_cycles/L2294_closed_cycle_lookahead_trap/_proof

[[theory/g0_cycles/L2294_closed_cycle_lookahead_trap/_index|..]]

***

## Literal cycle and coefficient vectors

Use W1 from
`wiki/theory/g0_cycles/L2289_global_lowbit_selector/evidence/assets/refuting_words.json`.
Reconstruct its primitive positive rational orbit x_i=n_i/d, with
minimum above one and d prime to six, and its literal annular placement
u_i=l_i*x_i. Write U_i=d*u_i, an integer. The canonical triangle
convention is the primitive determinant vector, with fallback (1,-2,1)
in increasing-u order when all three heights agree.

Put C_*=3e_1+e_2-4e_3. The literal rows a_1=1,a_2=2 and the common
height 126 at these positions give

\[
 C_*\cdot u=-2^{127}=:w.
\]

The following seven vectors, in the displayed coordinate order and zero
elsewhere, are primitive and satisfy Z_j dot 1=Z_j dot l=Z_j dot u=0:

| Coordinates | Coefficients |
| --- | --- |
| (4,5,6,7) | (-6,11,7,-12) |
| (8,9,10,11) | (9,-9,-8,8) |
| (13,14,15,16) | (9,-9,-8,8) |
| (19,20,21,22) | (-6,11,7,-12) |
| (23,24,25,26) | (9,-27,14,4) |
| (32,33,34,35) | (9,-9,-8,8) |
| (36,37,38,39) | (-6,11,7,-12) |

They can be derived as primitive cofactor vectors of the three-by-four
matrix with rows (1,l,U) on each listed quadruple. The replay checks
every equation directly. Their supports are disjoint from each other
and from supp(C_*).

Set a=6^747 and

\[
 C=aC_*+\sum_{j=1}^7 Z_j.
\]

Every Z_j has coefficient gcd one on its own support, so C is primitive.
It lies in both column kernels and has value a*w, of norm one.

## Every primitive normalizer is a two-prime unit

Consider any path of one or two steps

\[
 D=\operatorname{prim}(pC+qR),\qquad
 E=\operatorname{prim}(rD+sS),
 \qquad 1\le |p|,|q|,|r|,|s|\le3,
\]

where R,S are arbitrary canonical triangles from the entire W1 cycle.
There is no overlap restriction. Together their labeled supports meet
at most six of the seven disjoint Z_j blocks. Choose one untouched block.
On that block the first unnormalized vector is exactly pZ_j. If g_1 is
its full coefficient gcd, primitivity of Z_j gives g_1 divides |p|.
On the same block D equals (p/g_1)Z_j. If g_2 is the second coefficient
gcd, then g_2 divides |rp/g_1|. Consequently

\[
 g_1\mid |p|,\quad g_1g_2\mid |rp|,\quad
 g_1\le3,\quad g_1g_2\le9.
\]

All these gcds are products of powers of two and three. Dividing by
them therefore preserves the two-prime norm. The untouched block also
ensures that neither unnormalized coefficient vector is zero.

## A bound covering every canonical triangle and every two-step path

Let

\[
 L=\max(2,\max_i l_i),\quad
 V=3L\max_i|U_i|,\quad B=18V.
\]

Each coefficient of every primitive canonical triangle has magnitude at
most L, including the fallback. Hence |d(R dot u)|<=V for every R,
and likewise for S. Multiplying the value of E by the harmless unit
g_1*g_2 gives

\[
 g_1g_2(E\cdot u)
 =rp\,a w+rq(R\cdot u)+g_1s(S\cdot u).
\]

Thus its common-denominator numerator is rp*a*(d*w)+b, where

\[
 b=rq\,d(R\cdot u)+g_1s\,d(S\cdot u)\in\mathbb Z,
 \qquad |b|\le18V=B.
\]

For one step the same argument has |b|<=3V and is covered by B. The
exact reconstructed inputs have bitlength(B)=746 and satisfy

\[
 2^{747}>B,\quad 3^{747}>B,\quad
 6^{747}|dw|>B(d+1).
\]

If b=0, the value is a two-prime-unit multiple of w, so its norm is
exactly one. If b!=0, the two- and three-adic valuations of the leading
term are strictly higher than those of b. Therefore their sum has the
same two valuations as b. Since
2^v_2(b)*3^v_3(b)<=|b|<=B, its norm is at least

\[
 \frac{a|dw|-B}{dB}>1.
\]

The value is nonzero in both cases. Division by g_1*g_2 changes no norm.
This proves the assertion for every R,S and all stated multipliers
without enumerating pairs of canonical triangles.

## Consequence and exact scope

Let Gamma(C) be the short-addition neighborhood with nonzero p,q, and
define Phi(C) as the least norm among C and its nonzero-valued neighbors.
For the constructed C, Phi(C)=1 and Phi(D)>=1 for every D in Gamma(C).
So this one-step lookahead potential has no strictly decreasing neighbor,
even if all overlap restrictions are removed. The obvious two-step
return obtained by adding and then subtracting the same triangle is a
plateau, not a certificate.

W1 nevertheless has a four-point strict certificate, checked separately
with L2289. The construction therefore refutes a universal local-decrease
claim on all primitive kernel vectors. It makes no claim that a specified
search starting at a minimum canonical triangle reaches this padded
state, or that all paths to a strict certificate are blocked. The two
multipliers of the current state are required to be nonzero. A reset
that discards the current vector is outside the stated neighborhood.

The padding can also be removed algebraically by quotienting the zero-value
kernel, and free two-prime-unit rescaling removes the factor a. This is
why the result does not rule out a quotient-based method. On that
localized value module, however, unrestricted generation yields a
minimum of strip23(G)/d for the appropriate numerator gcd G. A strict
certificate still needs strip23(G)<d from the cyclic dynamics; assuming
d>1 in a saturated example does not prove the integer-cycle target.

No part of this obstruction treats rational states as ordinary integers.
The word is one actual closed positive rational 3x+1 orbit. The ordinary
3x-1 and 5x+1 controls keep all their nonzero integer values of norm at
least one. The coefficient and zero-kernel algebra supplies no
sign-specific cycle exclusion.
