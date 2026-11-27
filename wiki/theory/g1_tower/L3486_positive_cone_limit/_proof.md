---
name: theory/g1_tower/L3486_positive_cone_limit/_proof
title: Proof of the positive-cone limit
desc: |
  Complete author-recorded argument with its hypotheses and scope.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# Proof of the positive-cone limit

***

Write m=2^nu and Lambda={(a,b) in Z^2:a alpha+b=0 mod m}. Its index is m.
Let mu be the least a+b over its nonzero nonnegative vectors and B=m/mu.
The vector (0,m) shows that mu exists. Doubling a vector gives
B_(nu+1)>=B_nu.

## Positive rational values

If alpha=p/q>0 is reduced with q odd, then every such vector satisfies

    m <= ap+bq <= H(a+b),       H=max(p,q).

The left side holds because ap+bq is a positive integer divisible by m.
Thus B<=H. When m>=pq, solve ap+bq=m in nonnegative integers.
For p>q choose the representative a of m*p^(-1) modulo q in
(m/p-q,m/p]; then a>=0 and

    a+b < m/p+(p-q) < m/H+H.

For p<q choose 0<=a<q in that residue class; b=(m-ap)/q>=0 and

    a+b < m/q+q = m/H+H.

For p=q=1 use (a,b)=(m,0): mu=m<m+1. Hence in all cases

    B > H/(1+H^2/m),       m>=pq,

and B tends to H.

## A finite inverse estimate

The (floor(sqrt(m))+1)^2 integer points in the square
[0,floor(sqrt(m))]^2 occupy only m cosets of Lambda. Their differences
provide a nonzero lattice vector of sup norm at most sqrt(m). Choose one
u of least sup norm. It is primitive as an element of Lambda: division
inside Lambda would give a shorter nonzero vector.

Suppose B<=B0<sqrt(m)/2. If u or -u were in the closed positive quadrant,
mu<=2sqrt(m) and B>=sqrt(m)/2, a contradiction. Thus, up to sign,
u=(a,-b) with a,b>=1. Extend u to a lattice basis (u,v) with determinant m.
The points v+k u lie on

    b z_1+a z_2=m.

Its segment in the nonnegative quadrant has length
m*norm_2(u)/(ab)>=norm_2(u), because ab<=m. It contains one of these
lattice points, and every point on it has z_1+z_2<=m/min(a,b).
Therefore min(a,b)<=B<=B0.

Put A=max(a,b), h=min(a,b). Taking an integer multiple of u and adding
(0,m), or subtracting it from (m,0), gives a nonzero cone vector with
norm strictly less than mh/A+A. In detail, if b=A use
floor(m/b)u+(0,m), and if a=A use (m,0)-floor(m/a)u. Consequently

    B > 1/(h/A+A/m) >= (1/2)min(A/h,m/A).

Since m/A>=sqrt(m)>2B0, this forces A/h<2B0, and hence A<2B0^2.
We have proved that B<=B0<sqrt(m)/2 supplies

    1<=min(a,b)<=B0, max(a,b)<2B0^2, a alpha=b mod m.

If B_nu stays bounded at infinitely many unbounded precisions, one pair
from this finite box recurs. Its congruence then gives a alpha=b exactly.
Thus alpha is positive rational. Combined with the rational calculation,
this proves the asserted limit for every alpha in Z_2.

## Weighted certificates and the scope of the limit

The [[theory/g1_tower/L3485_weighted_window_saturation/_index|weighted-image theorem identifies each positive-cone optimum]] with B_v at its effective
precision v. Conversely, at T=L+1 choose A_1=1,C=0 and B=[f]_(<=L).
The weighted constraints hold and the evaluated first coordinate is odd.
The vertical vector gives odd-saturated image Lambda_T. Growing L
therefore reaches every finite precision; no rank assumption is needed
for this all-degree assertion. Finite fixed-degree stabilization is a
separate theorem.

This limit describes a same-sign statistic. It is not a prohibition on
integrality-sensitive signed constructions. At alpha=4/3, the pair (3,-4)
has no positive integer root and has arbitrarily high congruence order,
whereas B_nu tends to 4. The
[[theory/g1_tower/L3487_integer_root_free_envelope/_index|signed-envelope theorem formalizes that distinction]].
For any actual positive integer bank N, the cone limit is N, including
the cyclic controls for both offset signs and multipliers three and five.
No statement about which values H1 words attain follows from this theorem.
