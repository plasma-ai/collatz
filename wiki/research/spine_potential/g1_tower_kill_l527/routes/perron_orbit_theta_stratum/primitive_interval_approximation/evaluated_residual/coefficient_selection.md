---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/coefficient_selection
title: Endpoint divisibility and gap-row selection
desc: |
  Primitive determinant endpoints give sufficient non-collapse tests.
  A gap-row dominance condition also supplies the signed relative-width
  exit, but neither test includes a uniform row supplier.
tags: []
sources: []
created: 2026-10-21T00:10:00Z
updated: 2026-10-21T00:10:00Z
---

# Endpoint divisibility and gap-row selection

***

This author-recorded calculation by Plasma AI compares two
coefficient selectors for the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated
residual problem]]. Neither formal independence nor a successful
finite selection is promoted to uniform evaluated independence.
Use D=3^d, x=2^a, q=x/D in (1/8,1/4), R=Dz-x and
binary coefficients c_0=1, c_(j+1)=2^b_j c_j.

## Primitive endpoint tests

For formally independent integer order-M rows define E by

```text
P_0 Q_1-P_1 Q_0=z^M E.
```

Remove the power of z from E, then its integer content,
and call the resulting primitive polynomial E_*.
If q is a root of multiplicity mu, Gauss's lemma gives
R^mu dividing E_* in Z[z]. Consequently

```text
a mu <= v_2(E_*(0)),
d mu <= v_3(lc(E_*)).                            (1)
```

Indeed the constant coefficient of R^mu is (-x)^mu
and its leading coefficient is D^mu. Either endpoint
valuation below its threshold proves E(q)!=0. Integer
content must be removed, and a zero constant coefficient
must first be replaced by the lowest nonzero coefficient.
These are sufficient tests; their simultaneous failure is
not a proof of a root at q.

For a specified finite family of rows with formal rank two,
let chi be the primitive gcd of its nonzero determinant
residuals, after removing powers of z. The evaluated span
has rank two exactly when chi(q)!=0. Enlarging the family
can only replace chi by a divisor over Q[z]. Therefore a
nonzero evaluation of a gcd from a sampled family is already
a certificate for the larger family. A zero evaluation of
that sampled gcd proves collapse only of the sampled rows.
It does not compute the gcd over all rows in a height box.
The row lattice, normalization and height box must be fixed
before that latter object is used.

## An affordable binary control for the endpoint limitation

Take a period 1^u 0^v, with u,v coprime, p=u+v,
v-u=s in {1,2,4}, M>=2p and L=M-p. Define

```text
A=sum_(j<p)c_j z^j,   B=1-2^u z^p,
T=(1-z)(1-2z),        E_0=z^s-2^u,
S=2^[u floor((M+u+s+1)/p)],
Q_1=S rem_B[z^(M+s-1) T(1+2^u z^u)],
P_1=(Q_1 A-S z^M E_0)/B.                         (2)
```

These formulas are integral and have degrees at most L+s
and coefficient logarithm O(M) when M/p is bounded.
For a direct check, geometric summation gives

```text
T A=z(1-2^u z^u)+(1-2z)B,
z^s(1+2^u z^u)(1-2^u z^u)=E_0+2^u B.
```

They prove divisibility of the numerator in (2) by B.
Monomial reduction replaces z^j by
2^(-u floor(j/p))z^(j mod p), whose denominators S
clears. Since B(0)=1, the polynomial quotient P_1 is
integral. Its coefficients are those of Q_1 A/B below
degree M, giving the bound

```text
max(||P_1||,||Q_1||)<=6S(1+2^u)2^(L+s).
```

The pair (A,B),(P_1,Q_1) has determinant S z^M E_0.
It is evaluated-independent at q because E_0(q)<0.
Now replace only its first row by

```text
(Dz-2x)(A,B).
```

Its determinant residual, after primitive normalization,
is

```text
E_*=(Dz-2x)(z^s-2^u),
v_2(E_*(0))=a+u+1,  v_3(lc(E_*))=d,
E_*(q)=-x(q^s-2^u)!=0.                           (3)
```

Both endpoint tests in (1) now fail to exclude a root,
even though this is an actual binary, affordable pair
with nonzero evaluation. The larger degree remains L+s,
and the added coefficient logarithm is O(d). This is not
a counterexample to the all-short-row gcd selector: the
unmultiplied row is still available, and the gcd of the
two displayed residuals divides E_0, whose leading
coefficient is one.

The same word also admits a deliberately collapsed
affordable pair: take (P_1+R A,Q_1+R B) and (P_1,Q_1).
Its primitive determinant residual is R E_0. Both
evaluated vectors are the same nonzero vector. This
does not obstruct selection of the unmodified pair in
(2), and a failure of one chosen pair is not a failure
of the existential supplier.

If the row box uses the normalized coefficients
Q_j/(c_(L'+1)/c_(L'+1-j)) at cap L'=L+s, multiplying
all displayed rows by 2^L' makes them integral in that
lattice. This adds O(M) to their logarithmic height and
does not change their primitive determinant residuals.
The exact checker tests both the formulas and this
normalization on a small example and an actual logarithmic
window at the explicitly enlarged cap L+s.

The post-mortem is to use endpoints as inexpensive positive
certificates. A pair that passes both divisibility tests
is unresolved by those tests. A search failing to find a
pair is not a certificate of full-box collapse, and the
existing fixed-degree conductor prevents replacing the
missing argument by a short full span.

## A gap row gives the signed width exit

Suppose an integer order-M row of degree at most L<M
has the normalized denominator

```text
Q_j=kappa_j w_j,
kappa_j=c_(L+1)/c_(L+1-j).
```

Assume w_j=0 for j<v, w_v!=0, and the next J-1
coefficients vanish. Put

```text
G=sum_(j>=v+J)|w_j|,
G<=2^(J-1)|w_v|,  h=log_2(|w_v|+G).
```

After removing z^v, write the row as (P',Q'), with
retained contact K=M-v and degree ell<=L-v. Binary
ratios give kappa_j/kappa_v<=2^(j-v), so

```text
|Q'(q)| >= kappa_v |w_v|/2,
N(Q')=sum_j |Q'_j|2^(-j)<=kappa_v 2^h.
```

The first estimate follows by subtracting the tail from
the nonzero constant term and using 2q<1/2. Therefore
the relative width in
[[theory/g1_tower/L761_depth_relative_width_exit/_index|L761]]
satisfies

```text
eta=|Q'(q)|(1-2q)/(N(Q')(2q)^K)
    > 2^(K-h-2).                                (4)
```

In particular, if h<=K-2+theta d for a fixed theta<1,
then 2^d eta/(1+eta) tends to infinity. The fixed-denominator
and exact-depth literal interface excludes equality for
signed rational seeds, without a positivity assumption.
This is a conditional extension of the gap-row consumer;
it does not construct the required gap relation.

The price also keeps the lost contact explicit. The
normalized reconstruction bounds both original coefficient
heights by 2^(L+1+h), since c_(i-j)<=c_(L+1-j) for
i<=L. Removing z^v does not increase that height. For
L=floor(5M/8), M=ceil(16k/d), h=O(M), and the supplied
moving-height bound, its sufficient literal margin is

```text
a(M-v)-(L-v+1)log_2 D-(L+1+h)-3k-O(log M)
  >= (3M/8)log_2 D-3k-O(M+h+d+log M)
  = (6 log_2 3-3)k-o(k)>0.                       (5)
```

The fixed seed constant is absorbed eventually. Thus a
gap row satisfying the width hypothesis is fully usable
at this price. Uniform existence at the stated local
window dimensions remains unproved; a theorem requiring
a different ratio of available positions to path length
cannot be transferred by renaming its parameters.

## Standing and next test

The arguments and finite controls here are author-recorded.
The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/evidence/_index|evidence]]
reconstructs (2)-(3) and a gap-row instance of (4). No old
word census or claimed enumeration of a full height box
is used. The endpoint and gap tests are consumers beside
the constrained-carry numerator question; none supplies
uniform evaluated nonvanishing for arbitrary binary words.
