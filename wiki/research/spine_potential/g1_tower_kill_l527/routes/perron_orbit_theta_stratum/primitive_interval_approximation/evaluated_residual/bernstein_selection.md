---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bernstein_selection
title: A Bernstein cone for signed literal selection
desc: |
  Nonnegative Bernstein coordinates give relative-width loss O(M),
  with no factorization restriction. Exact local rows survive the
  earlier class obstructions; uniform existence and price remain open.
tags: []
sources: []
created: 2026-10-21T02:51:44Z
updated: 2026-10-21T02:51:44Z
---

# A Bernstein cone for signed literal selection

***

This author-recorded construction by Plasma AI replaces a restriction
on polynomial factors by a convex condition on the denominator. It is
one candidate for the open supplier in the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/_index|evaluated-residual
sketch]]. Its width theorem is proved below. The universal integer-row
construction is not proved, and the finite controls do not supply it.

## The cone and its width

For an integer L>=0, define

```text
B_(L,j)(z)=z^j(1-2z)^(L-j),       0<=j<=L,
Q(z)=sum_(j=0)^L beta_j B_(L,j)(z),
beta_j>=0,   not all beta_j zero.                       (1)
```

The beta_j may initially be real. Every summand is positive on
0<z<1/2, so Q has no zero there. With
N(Q)=sum_i |Q_i|2^(-i), the binomial theorem gives

```text
N(B_(L,j))=2^(L-2j),
B_(L,j)(q)/N(B_(L,j))
  =(2q)^j[(1-2q)/2]^(L-j)>4^(-L)                     (2)
```

for 1/8<q<1/4 and L>0. The triangle inequality and beta_j>=0
therefore imply Q(q)/N(Q)>=4^(-L), including L=0.
If (P,Q) is an order-M row of degree at most L<M, then

```text
eta=(1-2q)Q(q)/[N(Q)(2q)^M]
   >(1/2)4^(-L)(2q)^(-M).                            (3)
```

In particular log^+(1/eta)<=2L log 2+log 2=O(M).
The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/signed_growth|signed
orbit-growth consumer]] supplies eventual literal non-equality on
the logarithmic family. This use requires the hypothetical seed's
fixed rational denominator, unbounded exact depths and affine orbit
identity. It does not identify a real series with the literal seed.

No logarithmic-form bound, cyclotomic factorization or restriction
on the signs of the monomial coefficients is needed in (2)-(3).
An initial power of z is permitted; if removed, its contact loss
must still be recorded as in the parent sketch.

## The exact construction problem

Let c_0=1 and c_(i+1)=2^b_i c_i for arbitrary binary choices.
For M>L+1, put r=M-L-1 and define the integer matrix

```text
A_(n,j)=sum_(i=0)^(L-j) binom(L-j,i)(-2)^i c_(n-j-i),
L+1<=n<M,  0<=j<=L.                                  (4)
```

The indices in (4) are nonnegative. A vector beta as in (1)
gives formal contact precisely when A beta=0, with
P=(QH_M)_(<=L). Thus the proposed replacement has two separate
obligations at L=floor(5M/8)+o(M):

- For every permitted binary word in the supplied reduced-degree
  branch, find a nonzero nonnegative rational vector in ker A.
- Choose it so that, after clearing denominators and removing common
  integer content, the actual coefficients of P,Q meet
  log_2 C<=(M/4)log_2 D+o(Md).

Equation (3) then supplies the missing signed nonvanishing. Neither
obligation follows from the existence of an unrestricted short row.
An exact vector v with every entry of A^T v strictly positive would
refute the first obligation for that word and degree, since
v^T A beta could not vanish. Such a test must cover the complete
cone, not one failed choice of beta. A single expensive feasible
vector does not refute the second obligation.

## Why a generic rational solve does not price the row

Even if the cone is nonempty, a generic basic feasible vector
only gives a quadratic logarithmic height bound. Normalize
sum beta_j=1 and take an extreme point. Its support has at most
r+1 entries. A minimal-support nonnegative kernel vector is
given by minors of an integer matrix with at most r rows.
From c_i<=2^i and (4),

```text
|A_(n,j)|<=2^(n+L-2j)<2^(2M).
```

The determinant bound therefore gives an integer beta with

```text
log_2 max beta_j<=2Mr+(r/2)log_2 r.
```

Expansion in the basis (1), followed by multiplication by H_M,
adds only O(M+log M) to this bound. For r proportional to M,
the resulting O(M^2) logarithmic price does not establish the
required O(Md) price. This is a failed upper estimate, not a
lower bound on every feasible row. The binary structure must
improve the construction or its price.

## Exact controls and degree sensitivity

A half-degree version of the cone assertion already fails on a
short binary control. Take

```text
M=11, L=5,
(c_0,...,c_10)=(1,1,1,2,2,2,4,8,16,32,32).
```

The five contact equations have rank five, and their denominator
space is spanned by

```text
Q_*=1-10z+24z^2-16z^3+16z^4-16z^5.
```

Its coordinates in the basis B_(5,j) are
(1,0,-16,-32,0,16). No nonzero scalar multiple belongs to the
cone. This rules out obtaining (1) merely by taking a dimensionally
available half-degree row.

At the required local cap floor(5M/8)=6, however, the same word
has the height-two row

```text
Q=z-2z^2,
P=z-z^2-z^3-2z^5-2z^6,
beta=(0,1,8,24,32,16,0) in the degree-six basis.
```

Its exact contact is at least 11 and its beta is nonnegative.
Thus the failed half-degree test does not refute the proposed
degree-slack supplier. This is a finite degree control, not an
asymptotic lower bound.

A second retained control uses the first 64 coefficients of the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/trace_obstruction|trace
word]], with L=32. An explicit nonnegative integer beta gives
order-64 contact and an actual coefficient height of 90 bits.
The ratio of its leading and constant coefficients is not a
signed power of two. Every complete dyadic cyclotomic product
with nonzero constant term has such a ratio, so this row lies
outside the previously tested cyclotomic class. Its feedback
coefficients also have mixed signs. This demonstrates a real
enlargement of the admissible denominators.

The 64-coefficient prefix is not the full M=1928 obstruction
window, and no literal height contradiction is claimed at these
small parameters. Neither this control nor the smaller one proves
that the cone is nonempty for every word.

## Proof map and remaining test

The attempted proof is: construct an affordable integer point
of the binary contact kernel inside (1), apply (3), then use
signed orbit growth and the parent literal size inequality.
The last two implications are held at author standing. The
cone's existence and integer price are the deciding gaps.

The failed half-degree shortcut teaches that an arbitrary
minimal Pade denominator need not work. The exact examples
leave the degree-slack construction alive, including factors
outside the refuted cyclotomic class. The generic determinant
bound is insufficient even after feasibility is known.
A next construction must use the binary relations between
the columns in (4) to obtain a priced nonnegative kernel
vector, or an exact separating family must settle the
proposed cone supplier. Increasing a finite search is not
that missing argument.

## Verification

The [[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/cyclotomic_selection/evidence/_index|exact
evidence]] reconstructs the specified rows, basis changes,
contact, coefficient heights and width inequalities. It checks
the complete half-degree denominator space by exact modular
rank. The trace-prefix beta is retained as a mathematical
witness; its discovery solver is not a dependency of the
checker. All conclusions here are author-recorded, with
no independent verification or whole-link solution claim.
