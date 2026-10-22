---
name: theory/g1_tower/L944_unbounded_binary_denominator_coefficients/_proof
title: Coprime periodic superpositions with bounded poles and large coefficients
desc: |
  Pairwise coprime periods give binary contact until their first
  intersection. A growing collection of periods raises an early
  denominator coefficient while preserving stable poles, full
  affordability and bounded actual comparison.
tags: []
sources: []
created: 2026-10-21T22:35:48Z
updated: 2026-10-21T22:35:48Z
---

# Coprime periodic superpositions with bounded poles and large coefficients

This is the author-recorded proof by Plasma AI of
[[theory/g1_tower/L944_unbounded_binary_denominator_coefficients/_index|L944]].
The construction and estimates are elementary and self-contained.

## 1. The rational model and its binary interval

Let r>=2 and let 2<=t_0<...<t_(r-1) be pairwise coprime
integers. Write S=sum_i t_i and set

```text
T=2z^2,  G_i(T)=1+T+...+T^(t_i-1),
U(T)=product_i G_i(T),
V(T)=sum_i T^(t_i-1) product_(j!=i) G_j(T),
Q(z)=(1-T)U(T),
P(z)=(1+z)U(T)+zV(T).
```

The joint degree is p=2(S-r+1); deg P=p-1 and Q(0)=1.
The rational function has the exact decomposition

```text
F=P/Q=(1+z)/(1-T)+z sum_i T^(t_i-1)/(1-T^t_i).    (1)
```

Its coefficients are

```text
f_(2j)=2^j,
f_(2j+1)=2^j[1+sum_i 1_(t_i divides j+1)].         (2)
```

Before j=t_0 t_1-1, at most one indicator in (2) is one.
Consequently every consecutive ratio is one or two. At that
j exactly two are one: pairwise coprimality excludes any third
period dividing t_0 t_1. The first nonbinary ratio is three,
at index

```text
tau=2t_0 t_1-1.                                  (3)
```

Thus every M<=tau supplies a genuine binary prefix with full
contact M to P/Q. An infinite binary continuation of this
rational model is neither assumed nor true.

## 2. Primitivity, poles and the growing coefficient

Distinct G_i have disjoint roots: a common root would have
order dividing gcd(t_i,t_j)=1, while G_i(1)=t_i is nonzero.
At a root of G_i, only the ith term of zV survives in P,
and it is nonzero. At T=1,

```text
P=(product_i t_i)[1+z(1+sum_i 1/t_i)].
```

The points z=+1/sqrt(2) and z=-1/sqrt(2) cannot annul
this expression: in the negative case it would equate the
rational number 1+sum_i 1/t_i with sqrt(2). Hence P,Q
are coprime. The constant coefficient one makes the integer
pair primitive.

Every root of Q has |T|=1 and hence |z|=1/sqrt(2).
Every reciprocal root therefore has modulus sqrt(2). On the
other hand each G_i has linear coefficient one, so

```text
Q_0=1,       Q_2=2(r-1).                          (4)
```

As r grows, (4) violates every fixed coefficient envelope
|Q_j|<=|Q_0| A^j. This does not indicate a nearby pole.

## 3. The complete contact lattice and its full price

Suppose M<=tau and p<=L with p+L<M. For any degree-L
integer contact row (R,S_0), the determinant PS_0-RQ has
contact M and degree at most p+L. It vanishes identically.
Coprimality gives (R,S_0)=B(P,Q) with B in Q[z]. Since
Q(0)=1 and S_0 is integral, coefficient recursion in S_0=BQ
makes B integral. Necessarily deg B<=L-p. Thus

```text
z^j(P,Q),       0<=j<=L-p,                        (5)
```

is the entire saturated integer contact lattice. Its denominator
matrix has a unit triangular block on coefficients 0,...,L-p.
The truncated integer series 1/Q inverts that block; extending
by zero gives an integer right inverse. Formal linear
independence follows from Q!=0. The determinant argument gives
full rational kernel rank. All three ingredients of saturation
are present.

Let H_1=(r+2)2^S. Polynomial coefficient l1 norms at z=1 give

```text
height(Q)<=3 product_i (2^t_i-1)<3 times 2^S,
height(P)<=(r+2) product_i (2^t_i-1)<H_1.          (6)
```

For the second inequality, divide each summand of V(2) by
U(2): its ratio is 2^(t_i-1)/(2^t_i-1)<1. Since r>=2,
H_1 bounds both entries. Every shifted row in (5) has the
same height. If H>=H_1, all S_H is the full real contact
space; no allowed height inflation changes it.

If a particular multiple B(P,Q) has both entries zero at a
rational q with Q(q)!=0, then B(q)=0. Primitive Gauss
division by Dz-x therefore divides B, and the allowed row
zB(P,Q)/(Dz-x) remains a polynomial multiple within the
same cap. Individual stripping cannot create a second formal
or evaluated direction in this family.

## 4. Bounded actual comparison and an already paid width

For 0<q<1/4 put T_q=2q^2<1/8. Every G_i(T_q)>1,
so Q(q)>1-T_q>7/8. If t_0>=r+2, (1) gives

```text
1<F(q)<10/7+(2r/7)8^(-(t_0-1))<2.                (7)
```

Indeed the first summand is at most (5/4)/(7/8)=10/7;
the remaining sum is bounded using 1-T_q^t_i>7/8 and
t_i>=t_0. Also 1<H_M(q)<2 for a binary prefix of length
at least two. Thus the actual common error has magnitude
less than one.

The weighted coefficient norm satisfies

```text
N(Q)<= (1+1/2) product_i G_i(1/2)<(3/2)2^r,
Q(q)/N(Q)>7/(12 times 2^r).                       (8)
```

These are bounds on the original model row (P,Q), with its
full contact, degree and price in (6). They do not divide an
unpriced real combination. If Pi projects onto its complete
normalized denominator span and p_e=Pi((2q)^j), then
gamma=||p_e||_2^2/||p_e||_1 is at least the right side of
(8) divided by sqrt(L+1). This follows from
|p_e.v|<=||p_e||_infinity ||v||_1 and
||p_e||_1<=sqrt(L+1)||p_e||_2.

The integer weights c_(L+1-j)Q_j and the reverse factor
c_(L+1)<=2^(L+1) stay on that same row. Under the exact
normalization and signed-growth premises of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/affordable_lattice_width/projected_binary_selection/_index|supplier sketch]],
(7) gives a nonzero literal eventually. Membership in S_H
then selects a nonzero literal on an original paid generator.
This is an explicit independent exit from the counterfamily.

## 5. Parameters at every sufficiently late coupled window

For each large integer M define

```text
r=max{j>=2 : (j!)^4<=M},   W=r!,
a_0=floor(M/(6rW)),
t_i=a_0 W+1+iW,          0<=i<r.                  (9)
```

Then r tends to infinity, W<=M^(1/4), and
r<=1+(log_2 M)/4 because r!>=2^(r-1). Thus
Wr^2=o(M). The t_i are pairwise coprime: a prime dividing
both t_i,t_j would divide (j-i)W, could not divide W,
and hence would divide j-i. But every prime divisor of
1<=j-i<r divides r!=W, a contradiction.

Moreover t_0=M/(6r)+O(W), so t_0>=r+2 eventually and
tau/M tends to infinity. The binary interval in (3) includes
the full required M. A direct degree calculation gives

```text
p=2r a_0 W+Wr(r-1)+2=M/3+o(M).                    (10)
```

For L=floor(5M/8)+Delta with Delta>=0 and Delta=o(M),
one has p<=L and M-p-L=M/24-o(M)>0. The complete
lattice conclusion therefore applies throughout this cap slack.
By (6), log_2 H_1<=S+log_2(r+2)=O(M), whereas at the
coupled scales log_2 H_0=floor(M/4)log_2 D has order Md
and d tends to infinity. Hence H_1<=H_0 eventually. Every
complete span between the original affordable space and any
inflated affordable space is already the entire contact space.

Finally M=ceil(16 times 2^n/(n+6)) is smaller than 2^n
eventually. The prescribed transition intervals beginning at
2^n are disjoint then. Assign each interval the binary prefix
from (2), and assign arbitrary binary values elsewhere. This
constructs one infinite word realizing the family at every
sufficiently late window. Equation (4) now defeats every fixed
A on those same windows. Equations (7)--(8), with r=O(log M),
supply the bounded scalar and the weakened width criterion there.
All prices, contacts and cofinal quantifiers refer to the same rows.
