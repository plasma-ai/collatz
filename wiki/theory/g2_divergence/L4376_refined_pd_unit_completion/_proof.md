---
name: theory/g2_divergence/L4376_refined_pd_unit_completion/_proof
title: "Proof: Refined unit completion on actual pd starts"
desc: "A dominated phase submeasure, finite refinement, a two-jump inverse and exact source tuning give actual-pd critical images."
tags: []
sources: []
created: 2026-10-27T02:37:52Z
updated: 2026-10-27T02:37:52Z
---

# Proof: Refined unit completion on actual pd starts

***

All starts below belong to one fixed positive integer orbit. Put
z_t=x_t+1, P_t=3^O(t), and retain the exact prefix identity

```text
2^t z_t=P_t z_0+E_t,   c_t=E_t/P_t,   alpha_t=P_t/2^t.
ell_t=floor(log_3((P_t+E_t)/2^t)),
r_t=z_t mod 3^ell_t,   u_t=(z_t-r_t)/3^ell_t,
O'_t=O(t)-ell_t.
```

Use sufficiently late times, where all required levels exist. Finite
deposits and divergence imply alpha_t tends to infinity and ell_t tends
to infinity. Let rho=log_3 2, C=1+c_infinity, xi=z_0+c_infinity and
R=xi/C>1. L4361's ideal clock is ceil(t rho-log_3 C). Outside its
density-zero error set, the phase

```text
x_t=C 3^O'_t/2^t in [1,3)
```

follows an irrational rotation in logarithmic coordinates, and
u_t=floor(R x_t). For every fixed refinement h the corresponding
quotient is floor(3^h R x_t) outside a density-zero set: its shadow
error still tends to zero and there are only finitely many extra floor
boundaries. A fixed finite union of shifted error sets also has density
zero. This assertion fixes h and the window length before taking late
times; it is not uniform in a growing h.

## A positive phase submeasure of original pd starts

At shallow pd endpoints T_j tending to infinity, L4367 gives at least
(2/5)T_j-O(1) original pd starts in [0,T_j]. Normalize their phase
counting measures by T_j, not by their own counts. Pass to a weakly
convergent subsequence on the logarithmic circle, with limit eta.
The all-time phase measures converge to Haar measure, and the pd
measures are dominated by them. Thus

```text
eta([1,3))>=2/5,   0<=eta<=dx/(x ln 3).
```

In particular eta is absolutely continuous and has positive mass.
Deleting the fixed refinement/window error set does not change eta.
Every open interval of positive eta measure therefore has arbitrarily
late clean original pd starts. Positive mass is not being replaced by
full support.

## One small period realizing a finite template

Fix m>=2. Partition (1,3) by the finitely many clock boundaries through
m and choose an open sector I with eta(I)>0. On I the integers

```text
a_s=ceil(s rho-log_3 x),   0<=s<=m,
D=2^m,   n_s=3^a_s 2^(m-s)
```

are constant. Here a_0=0, consecutive increments are zero or one, and
there is no three-term plateau because 2rho>1. The n_s are distinct
positive integers, with D/3<=n_s<3D. All n_s exceed one for m>=2.
For common refinement h, put y=3^h R x/D. The refined rows on I are

```text
u_s^-(x)=floor(n_s y).
```

Every start in I has the same modified-clock increments a_s, so all
minimal alignment factors are one.

Consider any finite list of nonempty open subintervals of (0,1). For
some sufficiently large h, one interval
D[k,k+1]/(3^h R), contained in I, has positive eta measure in the
pullback of each prescribed subinterval. To prove this, choose epsilon>0
such that S={x in I: d eta/dx>=epsilon} has positive Lebesgue measure.
Let delta be the smallest length of a prescribed subinterval. At a density
point of S choose J compactly inside I with complement fraction below
delta/4. Take h large enough that the complete cells of the above grid
cover all but a delta/4 fraction of J. If every complete cell had zero
intersection measure with S on some prescribed subinterval, at least a
delta fraction of the complete-cell length would lie outside S. This
contradicts the choice of J. The good cell has positive eta measure on
every required pullback. Its h is now fixed; arbitrarily late clean
original pd starts realize all pieces. Distinct starts may be selected
even when two required neighborhoods coincide.

There is no estimate on h or on how late these starts must be.

## Integral interpolation by at most two jumps

At y=k+1/n_s the jump of row j is one precisely when n_s divides n_j.
Unique factorization in two and three gives

```text
n_s divides n_j  iff  j<=s and a_j=a_s.
```

The jump vector is therefore e_s, or e_(s-1)+e_s when s follows a
plateau step. In the latter case the jump at k+1/n_(s-1) is e_(s-1),
so subtraction gives e_s. All jump points used lie inside this period.
Choose left and right neighborhoods containing no other jump. At most
two signed differences, hence at most four columns with l1 norm at most
four and coefficient sum zero, give exactly e_s.

Apply the finite-template lemma to these neighborhoods with s=m. The
resulting actual starts have N_0=...=N_(m-1)=0 and N_m=1. All their
levels through m are available by taking them sufficiently late.
First value one also implies that their integer coefficient vector is
primitive. No shifted endpoint is asserted to be pd.

## Source tuning and complete content

Write y_i=k+v_i in the common period. The refined source at a start is
exactly

```text
alpha_i^-=3^h x_i/C=(D/xi)(k+v_i).
```

Since sum gamma_i=0, the large common integer k cancels. The scaled
source at shift m is

```text
s=(n_m/xi) sum_i gamma_i v_i.
```

Choose the unit-target pairs close enough that their template source
s_base has absolute value at most 1/(10 z_0). In the initial cell
0<v<1/n_max every row equals n_s k, so a difference of two columns
there annihilates all m+1 rows. Set p=ceil(100 xi/z_0), independent
of m. Since n_max/n_m<=9, a positive separation

```text
Delta=xi(1/z_0-s_base)/(p n_m)
```

fits well inside that initial cell. Add this pair with coefficients
(p,-p), oriented to contribute p Delta. The new template source is
exactly 1/z_0, with support at most six and l1 norm at most 4+2p.
Choose small open neighborhoods of the complete template to make the
actual source error less than any prescribed tolerance. The finite-template
lemma realizes them together in one common period; all integer rows remain
exact. This order of choices avoids selecting h from already sampled times.

For latest start T, the complete pair is integral, by the actual prefix
and residue identities, and satisfies

```text
A_m=3^a_m A_0,   B_m=2^(T+m)-z_0 A_m,
s=A_m/2^(T+m).
```

Every odd common divisor divides one. Thus the entire gcd is a power
of two. Dividing that gcd, L4360's identity yields

```text
2^sigma=1/(|s|+|1-z_0 s|)<=z_0.
```

As s tends to 1/z_0 the ratio tends to z_0. Choose source tolerances
tending to zero as m grows. The source is eventually nonzero. Its
primitive numerator is still divisible by 3^a_m, since only dyadic
content was removed; a_m tends to infinity. Primitive heights and then
precisions consequently tend to infinity, but their difference tends
only to log_2 z_0.

## Costs, controls and scope

At fixed h, writing r^-_t=z_t mod 3^(ell_t-h) and
d_t=(r_t-r^-_t)/3^(ell_t-h), one has

```text
u^-_t=3^h u_t+d_t,   0<=d_t<3^h,
A^-_s=3^h A_s,
B^-_s=3^h B_s+2^(T+s)[sum gamma_i lambda_i(s)d_(t_i+s)-(3^h-1)mu].
```

The full column weight is at most 3^h w_t+d_t. The correction is
shift dependent and cannot be dropped. Bounded coefficients do not
bound these individual weights. The source cancellation and the final
two-coefficient height calculation above retain their exact costs.

Finite tests verify the jump inverse through order 32 and full
refinement images on Collatz, V, quinary and full-digit histories.
Signed positive cycles do not meet the divergent positive-phase
premise. The construction uses original H2 only for the pd measure;
the fixed integer prefix is essential for the integral complete image.
It is not a map-specific exclusion argument. Neither these checks nor
the proof asserts unbounded surplus, level-relative occurrence, or a
proof of L528.
