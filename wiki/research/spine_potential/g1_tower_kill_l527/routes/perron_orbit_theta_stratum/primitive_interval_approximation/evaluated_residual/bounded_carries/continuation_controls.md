---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/continuation_controls
title: What small comparison models do not imply
desc: |
  Exact controls separate evaluated lifting from formal contact,
  long binary contact from continuation, and a valuation recurrence
  from an actual rational recurrence.
tags: []
sources: []
created: 2026-10-20T23:22:20Z
updated: 2026-10-20T23:22:20Z
---

# What small comparison models do not imply

***

These author-recorded controls by Plasma AI delimit the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/_index|balanced
comparison construction]]. They test intermediate assertions,
not the uniform literal supplier. Each leaves its missing
additional hypothesis visible.

## Evaluated lifting need not preserve even the first coefficient

Take d=6, a=7, D=729, x=128, N=665 and the constant
binary word b_j=0. Its fixed rational run value is

```text
y=-665/601,  A_j=-665,  B=601,
x A_(j+1)=D A_j+B N,  v_2(y+1)=6.
```

The balanced construction at h=2 gives

```text
P_j=P=-63+364z,
Q=65-302z-364z^2,
P-Q-zP=729z-128.                                 (1)
```

Both polynomials have height at most (D-1)/2=364.
Their evaluations satisfy P(q)/Q(q)=1/(1-q), with Q(q)>0.
Yet P(0)=-63 differs from Q(0)=65. Every transition carry
is the constant polynomial one. Hence the weighted carry
sum is 1+z+...+z^(M-1), for any M, and formal order M
does not follow from the lift.

This refutes the canonical contact-transfer inference even
for an actual binary rational orbit and arbitrarily large
M/h. It does not refute the commissioned supplier: the
depth is fixed, the value is bounded, and the constant
word has a degree-one formal row. In particular it is
outside the supplied two-dimensional degree branch for
large M. A different lift, namely the actual period row,
already has a literal exit in the logarithmic-depth setting.

The post-mortem is to retain the carry term in every use
of evaluated lifting. Choosing a low-degree representative
of a rational value cannot be treated as choosing a
low-degree approximant to the binary series.

This same example also prevents assigning the finite
carry value the literal denominator bound. Here

```text
K_M(q)=sum_(j<M)(128/729)^j,
den(K_M(q))=729^(M-1),
```

whereas the literal denominator is always 601. The
homogeneous numerator of K_M(q), of degree M-1, is a
3-unit because its top summand is 128^(M-1). This proves
the displayed reduced denominator. Its bounded real
value does not supply the missing arithmetic interface
after division by Dz-x.

The constrained return has a related exact failure control.
Suppose deg V<=r, deg W<=r+1, r+2<M and
R V K_M-W=0 mod z^M for this same constant word. Multiplying
by 1-z gives

```text
(1-z)W-R V=0 mod z^M.
```

Its degree is less than M, so this is a polynomial identity.
At q it forces W(q)=0. In fact W=R W_1 and
V=(1-z)W_1. Thus no coefficient-height increase can produce
a nonzero return inside this degree range. For M=20,r=10,
the short pair V=1-z, W=R exists and satisfies the
pigeonhole construction's degree and height bounds, but
its return is (Q,Q(1-z)) and its literal form vanishes.

At degree M-1 a nonzero return is possible: take V=1 and
W=(R K_M)_(<M). Then W(q)=-D q^M. For M=6 the
returned original-series row has degree five, above
floor(5M/8)=3, and its cleared form is B N x^6.
This tests the return identity without pretending to meet
the degree price.

The post-mortem is to distinguish a small constrained row
from one with numerator not divisible by R. The constant
word has low formal complexity and bounded value. Its
failure of the new numerator selector therefore leaves
the actual growing-depth, supplied-degree-branch problem
open, just as its nonzero canonical carry did.

## Fixed coefficient height does not repair linear continuation

Let p=17, r=18, t=2z^2 and

```text
S_m(t)=1+t+...+t^(m-1),
B(z)=(1-t)S_p(t)S_r(t),
A(z)=(1+z)S_p(t)S_r(t)
     +z t^(p-1)S_r(t)+z t^(r-1)S_p(t).
```

Thus

```text
F(z)=A/B=(1+z)/(1-t)
          +z t^(p-1)/(1-t^p)+z t^(r-1)/(1-t^r).  (2)
```

Its coefficients are

```text
[z^(2m)]F=2^m,
[z^(2m+1)]F=2^m(1+1_(p divides m+1)+1_(r divides m+1)).
```

Since p and r are coprime, its first forbidden ratio is
three, at coefficient index 2pr-1=611. All earlier adjacent
ratios are one or two. The denominator degree is 68 and
the numerator degree is 67.

The fraction is reduced. At a nontrivial p-th root of t,
only the second numerator summand survives; at a nontrivial
r-th root only the third survives. At t=1 the numerator
is (1+z)pr+z(p+r), which cannot vanish at either irrational
solution z=+/-1/sqrt(2). These cover all denominator roots.

For every positive integer T put

```text
F_T(z)=(1+z+...+z^(T-1))F(z^T).                   (3)
```

Each coefficient of F is repeated T times. Consequently
F_T has binary contact exactly 611T and first forbidden
ratio three at that index. Its reduced degrees are
68T-1 and 68T. Reducedness persists: a root of
1+z+...+z^(T-1) has z^T=1, while B(1) is nonzero.

The coefficients of A(z^T) occupy disjoint blocks after
multiplication by 1+z+...+z^(T-1). Thus the coefficient
height of both polynomials in (3) is independent of T.
For the displayed base pair its maximum is 3*2^33.
This follows directly from the triangular coefficients
of S_17 S_18: its top odd numerator coefficient is
3*2^33, and the top denominator coefficient is -2^34.
The same formula bounds every earlier coefficient.

In particular

```text
611T > 8(68T),  h/(611T)=68/611<1/8,
log_2(coefficient height)<35.
```

This refutes a proposed height-independent continuation
step even in this stronger linear-contact regime. It does
not refute a bounded-value exit. Every coefficient of F_T
is positive and at most 2^j at index j, so for 0<q<1/4,

```text
1 <= F_T(q) <= 1/(1-2q)<2.                        (4)
```

The real value is already harmless to the fixed-denominator,
growing-depth literal alternative. Also these long-contact
models have reduced degree below M/8 and therefore do not
belong to the supplied two-dimensional module branch.
The post-mortem is to seek evaluated exclusion or genuine
carry elimination; demanding infinite binary continuation
discards models for which the weaker exit already works.

## The valuation recurrence alone permits nonperiodic binary words

For m>=0 let epsilon_m be one at m=3^s, s>=2, and zero
elsewhere. Any three consecutive epsilon entries contain
at most one one. Define

```text
s_(2m)=m+epsilon_m,  s_(2m+1)=m+1,
c_j=2^s_j.
```

Then c_0=1 and

```text
b_(2m)=s_(2m+1)-s_(2m)=1-epsilon_m,
b_(2m+1)=s_(2m+2)-s_(2m+1)=epsilon_(m+1).
```

Thus this is an infinite actual binary-ratio sequence. For
every n>=0 the minimum of

```text
2+s_n,  1+s_(n+2),  s_(n+4)                     (5)
```

is attained at least twice. For even n these three numbers
are a common integer plus three consecutive epsilon entries;
for odd n they are equal. This is the necessary valuation
condition for a recurrence with coefficient valuations
(2,infinity,1,infinity,0).

The minimum-twice terminology and the separate minimality
condition are those of [Grigoriev, *Tropical recurrent
sequences*, Introduction and Definition 1.1](https://logic.pdmi.ras.ru/~grigorev/pub/tropical_recurrent_revised.pdf).
The calculation above uses no theorem from that source.
This sequence is not minimal: lowering s_(2m) by one at
one of the isolated raised entries preserves every
condition in (5).

Nor does c_j have a rational generating function. If it
did, the even subsequence divided by 2^m would satisfy a
rational linear recurrence. It equals 1+epsilon_m and
takes only the two values one and two. Its recurrence
states would then form a finite set, and deterministic
evolution would force eventual periodicity. Infinitely
many isolated ones with unbounded gaps make epsilon_m
not eventually periodic, a contradiction.

For the particularly simple polynomial Q=1+2z^2+4z^4,
condition (5) holds but its exact recurrence sum is
strictly positive. It is not an order-four polynomial
row for this word. Thus valuations have discarded the
integer cancellation that a row requires.

The post-mortem is specific: Newton valuations without
an exact lift or an independently proved minimality
hypothesis cannot supply periodicity here. The example
does not obstruct an argument retaining the full signed
coefficients of the bounded carries, or an affordable
row selected by a different construction.

## Evidence and scope

The
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/evaluated_residual/bounded_carries/evidence/_index|exact
checker]] reconstructs (1), three dilations of (2), and
a fixed initial portion of (5). It checks the first bad
ratio rather than replacing it by a maximum observed
contact. The arguments above establish the infinite
families and the nonperiodicity assertion; finite sampling
is not used for either conclusion. All findings are
author-recorded, and no whole-family literal exclusion
is asserted.
