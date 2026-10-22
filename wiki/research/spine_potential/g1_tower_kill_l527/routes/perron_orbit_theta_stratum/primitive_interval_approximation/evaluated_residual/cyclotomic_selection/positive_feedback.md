---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/positive_feedback
title: Positive feedback is exactly a repeated binary tail
desc: |
  Binary endpoint ratios force every active lag in a nonnegative
  recurrence to repeat the constrained tail. A binomial row follows,
  so positive feedback cannot bypass the trace-word obstruction.
tags: []
sources: []
created: 2026-10-21T02:51:44Z
updated: 2026-10-21T02:51:44Z
---

# Positive feedback is exactly a repeated binary tail

***

This author-recorded argument by Plasma AI tests a replacement for
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/_index|cyclotomic
denominator selection]]. A general recurrence with nonnegative
feedback need not have a factorization into cyclotomic compositions.
It nevertheless reduces to a binomial certificate when the coefficients
have the exact binary ratios one and two.

## Statement

Let c_0=1, c_(i+1)=2^b_i c_i with b_i in {0,1}, and
1<=L<=K-2. There exists a real row of degree at most L,
contact K, and denominator

```text
Q(z)=1-sum_(1<=j<=L) a_j z^j,   a_j>=0,              (1)
```

if and only if some lag j in {1,...,L} has

```text
(b_(L+1),...,b_(K-2))
  =(b_(L+1-j),...,b_(K-2-j)).                         (2)
```

An empty bit block, when K=L+2, counts as a match. Every
lag with a_j>0 in (1) satisfies (2). Conversely, a matching
lag supplies the integer row

```text
Q_*(z)=1-gamma z^j,
gamma=c_(L+1)/c_(L+1-j)=2^s,   0<=s<=j,
P_*=(Q_* H_K)_(<=L).                                 (3)
```

Its contact is K, its degree is at most L, and its
coefficient height is at most 2^L. Thus permitting real
nonnegative coefficients in (1), without a height bound,
does not enlarge the set of binary windows for which a
certificate exists.

## The binary convexity argument

Put r=K-L-1>=1 and, for 0<=h<r, write

```text
V_0(h)=c_(L+1+h)/c_(L+1),
V_j(h)=c_(L+1+h-j)/c_(L+1-j),
w_j=a_j c_(L+1-j)/c_(L+1).
```

The contact equations at indices L+1 through K-1 say

```text
V_0=sum_j w_j V_j,   w_j>=0,   sum_j w_j=1.          (4)
```

Every vector starts at 1 and each successive ratio is 1
or 2. At the first step, an average of numbers in {1,2}
equals the endpoint 1 or 2 only if every term with
positive weight equals that endpoint. Therefore every
active V_j agrees with V_0 at that step. Inductively,
their preceding values already agree, so cancellation
of that common value reduces the next step to the same
endpoint argument. All active vectors agree for every
0<=h<r, exactly condition (2).

For a matching lag, the ratio
c_(L+1+h)/c_(L+1+h-j) stays equal to gamma throughout
the contact tail. Hence the coefficients of Q_* H_K
at indices L+1 through K-1 vanish. This proves (3).
For n<=L, both c_n and gamma c_(n-j), when present,
are at most 2^n; their difference has absolute value
at most 2^n. Also gamma<=2^j<=2^L, proving the height.

The discrete endpoints are essential. With only ratios
in [1,2], the vector (1,3/2) is the average of (1,1)
and (1,2), although neither vector agrees with it.
No continuously ratio-bounded conductor is being treated
as a binary word in this proof.

## The valid width consumer

Even before selecting a matching lag, the first contact
equation in (1) gives

```text
sum_j a_j 2^(-j)<=1,
N(Q)=1+sum_j a_j 2^(-j)<=2,
Q(q)>=1-2q>0        for 0<q<1/4.
```

The first inequality uses
c_(L+1-j)/c_(L+1)>=2^(-j). The second estimate on Q(q)
uses (2q)^j<=2q for j>=1. Consequently

```text
eta=(1-2q)|Q(q)|/[N(Q)(2q)^K]
   >=(1-2q)^2/[2(2q)^K]>(2q)^(-K)/8.                (5)
```

This supplies the signed literal exit through
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth|orbit
growth]], with no logarithmic-form input. The obstruction
is the existence of (1), not its real width or the height
of the extracted integer row.

## The trace family rules out this replacement

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/trace_obstruction|binary
trace construction]] excludes every binomial row of degree
at most L and contact M at its stated parameters. By
(1)-(3), it also excludes every denominator whose first
nonzero coefficient has one sign and all later coefficients
have the opposite sign or are zero.

To include a common initial z^v, remove it first. The
new degree cap is L-v and contact is M-v. The preceding
argument produces a binomial row at those parameters;
multiplying back by z^v gives a row of the excluded
cyclotomic class at the original degree and contact.
A constant remaining denominator cannot have contact
greater than its numerator degree plus one because all
coefficients c_i are positive. This covers that boundary
case as well.

The failed attempt was to enlarge the safe value class
from explicitly factored denominators to all nonnegative
feedback recurrences. Binary convexity shows that this
enlargement supplies no new windows. Raising its height
cannot help. A remaining width construction must permit
mixed feedback signs; a positive real quotient alone does
not imply the sign pattern (1).

## Verification

This proof is author-recorded, without independent
verification. The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/evidence/_index|exact
checker]] tests the fixed trace word's tail at the enlarged
degree, constructs specified matching-lag controls and
checks (3)-(5), including the continuous-ratio countercontrol.
The equivalence for all binary words is the proof above,
not an enumeration.
