---
name: theory/models_computation/L13127_thue_contact_continuation/_proof
title: "Proof of the Thue contact and continuation bounds"
desc: "Bounded gaps between maximum Thue discrepancies control Newton edges; row reduction and finite-grid counting give the formal consequences."
tags: []
sources: []
created: 2026-10-30T11:38:00Z
updated: 2026-10-30T11:38:00Z
---

# Proof of the Thue contact and continuation bounds

This is an author-recorded proof of
[[theory/models_computation/L13127_thue_contact_continuation/_index|the complete formal statement]].
All polynomial norms below are coefficient suprema. Zero coefficients have
ternary valuation infinity.

## Exact source profile and six-index edges

The numerator defining M_l is divisible by 5: modulo 5 its two terms are
both 2*2^l. It is positive because 7*2^28>51*3^15 and 32>27.
It is odd and prime to 3, since its numerator is odd and is nonzero modulo 3.
The complementary Thue pair gives

```text
epsilon_(2m)=epsilon_m, epsilon_(2m+1)=1-epsilon_m,
E_(2m)=m+epsilon_m, E_(2m+1)=m+1.
```

Consequently e_l=E_l-l/2 belongs to {0,1/2,1}. At exponent zero the
coefficient is h_0+h_1, whose summands have distinct ternary valuations
-15 and -46. Indexing the distinct support by l>=1 therefore gives

```text
v3(G_(C(l)))=-(61/2)l-15-e_l.                         (1)
```

The indices with e_l=1 are exactly l=2m with epsilon_m=1. The first is
2, and consecutive such indices are at most six apart. Indeed any three
consecutive Thue entries contain a complementary pair and hence a one.

For weight w>0 a minimizing support index minimizes

```text
g_w(l)-e_l,  g_w(l)=w*l(l-1)/2-(61/2)l-15.
```

The quadratic g_w is strictly convex. If l<j<m, e_j=1, and l,m both
minimize, strict convexity gives

```text
g_w(j)-1
 < ((m-j)/(m-l))(g_w(l)-e_l)
   +((j-l)/(m-l))(g_w(m)-e_m).
```

This contradicts minimality. Thus no e_j=1 index is strictly between
two minimizing indices. The bounded gaps, including the initial interval
starting at l=1, imply m-l<=6. In particular,

```text
C(m)-C(l)<=C(l+6)-C(l)=6l+15.                        (2)
```

The minima exist because the positive quadratic term dominates the
linear valuation term. This proves (2) for every negative-slope edge of
the infinite Newton polygon; no finite hull extrapolation is used.

## Contact degree

Suppose a nonzero pair (A,B) has degrees at most d and contact order
R>d. Then A is nonzero. For a nonzero series H with coefficient
valuations bounded below by -O(sqrt(n+1)), set

```text
w_w(H)=min_n(v3(H_n)+w*n).
```

This hypothesis holds for A, G and AG, the last by the convolution
valuation inequality. Each minimum has a finite nonempty index set.
The least and greatest minimizing exponents of AG are sums of the
corresponding extrema for A and G. At either extreme there is a unique
pair of minimizing indices. Every other product term at that exponent
has strictly larger valuation and cannot cancel it. This also proves
w_w(AG)=w_w(A)+w_w(G).

For sufficiently large w the minimizing exponent of AG is its lowest
nonzero degree, at most d. As w decreases to zero, w_w(G) tends to
minus infinity by (1), whereas w_w(A) stays bounded. Minimizers of AG
therefore eventually exceed every fixed bound. There is a positive
weight where its extreme minimizing exponents n_-<=d and n_+>=R
straddle the empty coefficient interval d+1,...,R-1. For rigor, on
any compact interval of positive weights only finitely many exponents
can minimize. Their weights are affine and continuous, so the change
from the low side to the high side has a tie.

Let s_-,s_+ be the corresponding extreme exponents of A and C(l),C(m)
those of G. Then C(l)<=n_-<=d and l<=L_d. By (2),

```text
R-d<=n_+-n_-=(s_+-s_-)+(C(m)-C(l))<=d+6L_d+15.
```

This proves R<=2d+6L_d+15. In particular G is not a rational formal
series: a fixed rational representation would give fixed d and
arbitrarily large R, contradicting this inequality.

## Reduced module and whole saturation

The rational polynomial contact module of order R has basis
(1,G_<R),(0,Q^R), with determinant Q^R. When two rows have the same
leading position, subtract a polynomial multiple to cancel the leading
term; choose the rightmost position at a degree tie. The
degree/leading-position order strictly decreases. Unimodular row
reduction terminates in two rows with distinct leading positions.

Their degrees delta_1<=delta_2 sum to R because the leading determinant
cannot cancel. They also have predictable degree: a nonzero combination
p*b_1+q*b_2 has degree max(deg p+delta_1,deg q+delta_2), omitting
zero terms. If the degrees tie, distinct leading positions prevent
cancellation of both leading coordinates. Hence delta_1 is the minimum
nonzero contact degree and delta_1<=floor(R/2). The contact bound gives

```text
delta_2=R-delta_1<=R/2+3L_floor(R/2)+15/2.            (3)
```

Suppose the right side is at most D. Every monomial multiple of either
reduced generator of total degree at most D+2 is Q^j, 0<=j<=2, times
a multiple of degree at most D. Clearing denominators of rational
contacts does not change their rational spans. It follows that

```text
span_Q P_(D+2,R)=sum_(j=0..2)Q^j span_Q P_(D,R).
```

Intersecting with the full ambient integer coefficient space proves the
stated saturation identity. Imposing the coefficient equations at
R,R+1,R+2 on that lattice gives exactly P_(D+2,R+3). All old equations
and both full polynomial coordinates remain present. No unsaturated
equality is claimed.

For R=floor(3D/2), use L_floor(R/2)<=sqrt(R)+1. If D>=384, then
sqrt(3D/2)<=D/16, so the right side of (3) is at most
15D/16+21/2<=D. This proves the explicit sufficient threshold.

## Short independent formal pairs by finite-grid counting

Fix 1/2<a<1 and d=ceil(R/2+R^a). Use all R coefficient equations
on the n=2d+2 coefficients of (A,B). Their integer matrix has entry
bound B_R with log B_R=O(sqrt(R)). To see this directly, put
J=max{l:C(l)<R}. A common denominator is 3^(31J+16).
The complete coefficients h_l are bounded in absolute value by a
constant independent of l: in

```text
h_l=(2/3)^E_l (2^38/3^27)^l
       (-51/5+(56/5)(32/27)^(l+5)),
```

both geometric bases 2^38/3^27 and 2^43/3^30 are less than one.
Since J=O(sqrt(R)), clearing the matrix proves the entry bound.
Select m<=R independent rows; their integer kernel is unchanged.

Here is the counting estimate used. Let V be any rational subspace
of the kernel of dimension at most k<n-m. Map the grid {0,...,H}^n
by the matrix. It has at most (3nB_R H)^m images for H>=1.
Some fiber therefore contains more than
H^(n-m)/(3nB_R)^m points. Differences from one point lie in the
integer kernel and [-H,H]^n. A k-dimensional subspace contains at
most (2H+1)^k<=(3H)^k such points: select k coordinate projections
that are injective on that subspace. Consequently, if

```text
H^(n-m-k)>3^k(3nB_R)^m,                             (4)
```

there is a kernel vector of norm at most H outside V.

Every one-dimensional Q(Q)-line intersects the contact module in a
principal polynomial module. To verify the dimension needed here,
write a primitive polynomial pair (u,v) for the line. Polynomial
pairs on the line are exactly p(u,v), by a polynomial Bezout identity.
If nu is the finite order of uG-v, contact requires divisibility of
p by Q^max(0,R-nu). The order is finite by formal irrationality.
Thus the line's contact generator has degree e>=delta_1 and its
degree-at-most-d part has dimension at most

```text
k=d-delta_1+1.
```

The first nonzero vector is provided by (4) with V={0}. Apply the same
bound to its Q(Q)-line for a second vector. By (3),

```text
n-m-k>=d+delta_1-R+1>=R^a-O(sqrt(R)).                (5)
```

For sufficiently large R this is positive. Choosing an integer H
strictly satisfying (4), with m<=R and k=O(R), gives

```text
log H=O(R^(3/2-a)+R^(1-a)log(R))=o(R).
```

The two vectors are independent over Q(Q), hence over Q[Q]. Their
nonzero determinant vanishes to order at least R, so it is Q^R S(Q)
with S integral and deg S<=2d-R. Each determinant coefficient is a
sum of at most 2(d+1) products bounded by H^2. Therefore log||S||=o(R).

This proves a short formal pencil, not a short pencil with nonzero
specialized determinant. In particular an extra factor
6561Q-1024 in S is fully compatible with the proof. Nor does this
counting estimate bound a complete integer basis or an odd-cone lift.
