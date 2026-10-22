---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/reciprocal_series
title: Reciprocal coefficients, positive interpolation, and the degree loss
desc: |
  Renewal coefficients give a uniformly bounded reciprocal series and
  an explicit centered integral lift. Its truncation need not have the
  required order. A Schur construction preserves real nonvanishing and
  order but can exceed the allowed degree.
tags: []
sources: []
created: 2026-10-21T10:02:54Z
updated: 2026-10-21T10:02:54Z
---

# Reciprocal coefficients, positive interpolation, and the degree loss

**Standing.** Author investigation by Plasma AI. The reciprocal bounds,
clearing, and exact finite failures below are proved. They test a
replacement for the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/variable_block_selection/weighted_forms/relative_selection/_index|unresolved simultaneous quotient selector]].
They do not exclude arbitrary positive realizers or provide a new
completed proof sketch for that exclusion.

Keep the fixed binary source, `F=sum b_j X^j`, `b_j=(2/3)^S_j`,
`x=512/729`, and centered parameters from that page. The proposed
replacement was to construct a budgeted integral pair with Q(x) and
P(x) positive. For a literal positive source, Z_0>=4, so
`A=217-128Z_0<0`; such a pair has `AQ(x)-217P(x)!=0`.
If its order is N and its degrees at most d, L778 then supplies the
contradiction at unbounded fixed-source levels. Order, degree, integral
height, and positivity must belong to the same pair.

## A bounded reciprocal with explicit prime-three denominators

The sequence b_j is positive and nonincreasing. Put

```text
delta_j=b_(j-1)-b_j>=0,        j>=1,
D(X)=sum_(j>=1)delta_j X^j=1-(1-X)F(X).
```

Telescoping gives `sum delta_j<=1`. Define the formal renewal series
`U=1/(1-D)=sum u_j X^j`. Its coefficients satisfy

```text
u_0=1, u_n=sum_(j=1..n)delta_j u_(n-j),
0<=u_n<=1.
```

The bound follows by induction and `sum_(j=1..n)delta_j<=1`.
Consequently the reciprocal series has the exact form

```text
G=1/F=(1-X)U=sum g_j X^j,
g_0=1, g_n=u_n-u_(n-1),             |g_n|<=1.         (1)
```

Moreover, `3^j b_j=2^S_j 3^(j-S_j)` is integral. The series
F(3X) has constant coefficient one and integer coefficients, so its
formal inverse also has integer coefficients, by the coefficient
recursion. Thus

```text
3^j g_j is an integer for every j.                    (2)
```

Equations (1)--(2) use the cumulative source counts. They are not an
annihilation rule imported from a sign sequence.

## Centered height and nonvanishing are paid; order is not

Let `d=2r`, `N=3r+1`, and set

```text
T=2^S_a 3^(3r),
Q=T sum_(k=0..d)g_k X^k,          P=T.                (3)
```

The coefficients of Q are integers. In fact the original centered
coordinates are integers:

```text
u_k=(T/L_k)g_k
   =2^S_(a-k) 3^[3r-S_(a-k)+m] g_k,
||u||<=3^(3r+m)<=3^[3r+ceil(r/2)]<=H_4.              (4)
```

For integrality, (2) leaves at least `3r-k` powers of three in
Tg_k. This is at least `S_(a-k)-m`, since `a<=3r` and
`S_(a-k)<=a-k`. The factor `2^S_a` clears every centered
two-power. The real bound in (4) uses `|g_k|<=1` and
`(2/3)^S_(a-k)<=1`. The numerator P is exactly the degree-d
truncation of QF.

The coefficient bound in (1) makes G converge in the real unit disk,
where it is 1/F. Also `1/F(x)>=1-x`. Therefore

```text
Q(x)/T >= 1-x-x^(d+1)/(1-x)>0                       (5)
```

for every r>=3. The last assertion follows from the exact inequality
`512^7<217^2*729^5` and `0<x<1`. Since P>0, (3) has nonzero
seed functional for every actual positive anchor. Neither this real
argument nor (1) identifies real and 2-adic evaluations.

However,

```text
QF-P=-T F sum_(j>d)g_j X^j.                          (6)
```

Because F has constant term one, its order is the first nonzero g_j
after d, or infinity if none exists. Thus (3) meets the required
order if and only if

```text
g_(d+1)=...=g_(3r)=0.                                (7)
```

This proves a conditional supplier when (7) occurs at unbounded levels
of a fixed actual source. No such occurrence is proved for arbitrary
sources, and this special condition is not the target's conclusion.

An exact normal-prefix failure is

```text
r=4, s=6, eta=010110010111,
g_9=-29/243,        [X^9](QF-P)/T=29/243.             (8)
```

The required order is 13, while the actual order is 9. The centered
height and positivity checks pass. The shifted normal determinant at
s=6 is nonzero, and a literal positive finite cylinder realizes the
prescribed depths. This refutes the proposed automatic order gain,
not an assertion about an infinite actual orbit. A second normal
control at r=8 has first error `1319/59049` at degree 17 rather
than the required order 25. On the one-event control r=19, s=29,
the reciprocal has its next omitted coefficient at degree 58 and
does meet the required order, which checks the positive side of (7).

## A positive interpolation attempt pays order by using more degree

The renewal transform also gives `|D(z)|<1` for `|z|<1`:
`D(0)=0`, its coefficients are nonnegative, and their sum is at most
one. This suggested rational interpolation inside the unit disk as
a way to preserve real nonvanishing while increasing order.

The elementary real-coefficient Schur recursion is

```text
gamma_j=f_j(0),
f_(j+1)=(f_j-gamma_j)/(X(1-gamma_j f_j)),
f_j=(gamma_j+X f_(j+1))/(1+gamma_j X f_(j+1)).         (9)
```

For a nonconstant disk map f_j, `|gamma_j|<1`. The first fractional
linear map sends the disk into itself and vanishes at zero; division
by X remains a disk map by the maximum-modulus proof of Schwarz's
lemma. A boundary constant terminates the rational case. Under a
hypothetical positive realizer, L777's nonrationality excludes that
termination. All finite operations on rational Taylor data in (9)
are rational.

Take the N parameters determined by D through degree N-1, put the
remaining tail equal to zero, and reverse (9). The difference formula
for one reverse step multiplies the difference of two tails by X
times a unit at zero. Thus the resulting rational function J/B agrees
with D to order N. Normalize B(0)=1 and remove common factors. Its
denominator has no zero in the real interval [0,x], and
`-1<J(x)/B(x)<1`. The pair

```text
Q=(1-X)B,          P=B-J                             (10)
```

therefore has order N against F and Q(x),P(x)>0. These statements
are direct consequences of (9), not an imported height theorem.

Starting at a constant, the reverse steps provide degree at most N-1
for (10); they do not provide degree at most 2r. After exact
cancellation, the same control (8) gives

```text
deg Q=11, deg P=12,             required maximum 8.   (11)
```

The r=8 control gives degrees 23 and 24, with maximum allowed 16.
The driver verifies the entire order and both signs before checking
this failure. Clearing rational coefficients cannot lower these
degrees. Nor has the recursion paid a uniform centered integral
height: its denominators include the factors `1-gamma_j^2`.

For comparison, Vladimir Bolotnikov's *An algorithm for finding low
degree rational solutions to the Schur coefficient problem*,
[author's manuscript](https://www.math.wm.edu/~vladi/fea.pdf),
Section 1, pages 1--5, distinguishes rational interpolation with a
degree bound from interpolation that also stays in the Schur class.
Its zero-parameter construction on page 4 gives degree at most n
from n+1 prescribed coefficients, consistent with (11), rather than
the degree reduction needed here. The statement and recursion were
inspected, including that page image; no theorem from the manuscript
is a premise of this argument and no coefficient-height conclusion
is imported.

## An all-level nonnegative-numerator shortcut also fails

A stronger positivity shortcut would ask for a nonzero order pair
whose numerator has only nonnegative coefficients. Reciprocal
convolution makes this a small exact cone question, without a height
bound. It can fail even at an aligned normal prefix:

```text
r=3, s=5, d=6, N=10, eta=111000011,
det(b_(i+j+1))_(0<=i,j<5)=8192/129140163,
(g_0,...,g_9)=(1,-2/3,0,0,-8/81,-8/243,-8/243,
               -8/243,496/6561,256/19683).            (12)
```

For any degree-six pair with `QF-P=O(X^10)`, multiplication by
G gives `PG-Q=O(X^10)`. Therefore its numerator coefficients p_k
satisfy `Mp=0`, where `M_(j,k)=g_(j-k)` for j=7,8,9 and k=0,...,6.
The explicit rational dual is

```text
y=(-10693/216,-77/12,-89/8),
y M=(1,1,14482/6561,11956/2187,1,89/81,10693/324).    (13)
```

Every entry in (13) is strictly positive. Thus `p>=0` and `Mp=0`
force p=0, and then Q=0. This excludes the whole nonnegative-numerator
cone on that prefix, including arbitrarily high integral coefficients.
The driver checks the dual, the normal determinant, and an actual
positive finite cylinder. This is not an infinite positive realizer,
nor a refutation of an eventual favorable-level assertion on one such
source. It also leaves open pairs with mixed numerator coefficients
but positive value at x.

## Post-mortem

The reciprocal attempt offered actual integral height and arithmetic
nonvanishing, with the useful bound (4). Its failure is exactly (6):
causal inversion on the full truncated series does not preserve the
two-sided degree restriction. Restoring the missing equations gives
another order kernel; it does not remove their integral selection
problem.

The Schur attempt then sought positivity and the full order together.
It succeeds at those properties but fails the degree budget in (11),
before a uniform denominator bound is available. This is a failure of
the specified zero-tail supplier, not of every positive rational
interpolant. A useful repair would have to construct degree-2r
interpolants with the original order and centered integral height;
the inspected source and these calculations do not supply them.

The subsequent coefficientwise-positivity attempt would have avoided
the Schur degree loss by solving the original reciprocal order
equations inside a positive cone. Equations (12)--(13) refute that
all-level supplier over the rationals, before any integer height is
paid. A new positive-evaluation construction must allow mixed
coefficients or prove a genuine same-source favorable-level
restriction; merely improving denominator clearing cannot repair it.

Accordingly these attempts do not replace the unresolved simultaneous
quotient construction. A larger finite sample of zero-tail approximants
would not settle its missing uniform estimate. The retained failures
prevent using bounded reciprocal coefficients or disk boundedness as
an automatic weighted annihilator.
