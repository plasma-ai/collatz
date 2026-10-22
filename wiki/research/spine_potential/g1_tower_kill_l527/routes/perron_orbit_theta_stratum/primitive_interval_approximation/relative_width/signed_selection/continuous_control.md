---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/signed_selection/continuous_control
title: A hidden pole under continuous ratio bounds
desc: |
  An affordable degree-two model has a long positive ratio-bounded
  prefix and negative prescribed evaluation. Its first ratio is
  not binary, so it tests only a continuous relaxation.
tags: []
sources: []
created: 2026-10-20T22:22:04Z
updated: 2026-10-20T22:22:04Z
---

# A hidden pole under continuous ratio bounds

***

This is an author-recorded failure control by Plasma AI for
the [signed selection attack](_index.md). It is not a binary
word, a positive realizer, or a counterexample to L527.

## Construction and exact price

Let M>=4 and q=x/D in (1/8,1/4), with positive integers
x,D. Set

```text
T=2^(4M+10), rho=q-1/T, omega=128/T,
F(z)=1/(1-z)+omega*z/(1-z/rho).
```

Here 1/9<rho<q. Its Taylor coefficients are

```text
c_0=1,
c_n=1+omega*rho^(-(n-1))  (n>=1).                  (1)
```

They are positive and increasing. For n>=1 the upper ratio
bound c_(n+1)<=2c_n is equivalent to

```text
omega*rho^(-(n-1))*(rho^(-1)-2)<=1.
```

For n<=M-2 its left side is less than

```text
(128/T)*9^(M-2)*7=(7/648)(9/16)^M<1.
```

Also 1<c_1<2. Thus every prefix ratio lies in [1,2],
and the very first ratio already fails the literal set {1,2}.

At the prescribed evaluation point,

```text
F(q)=1/(1-q)-128*q*rho
    <4/3-16/9<0.                                  (2)
```

For integral polynomials put A=TD and B=Tx-D:

```text
Q(z)=T(1-z)(B-Az),
P(z)=T(B-Az)+128 B z(1-z).                          (3)
```

Then P/Q=F and both degrees are two. The two roots of Q
are 1 and rho. At 1 the numerator is T(B-A), which is
nonzero. At rho it is 128 B rho(1-rho), also nonzero.
Thus there is no common nonconstant polynomial factor.
Joint integer content may be removed.

Since 0<B<A/4 and T>=128, the joint coefficient height
in (3) is below (5/4)T^2D. For M>=32 this is at most

```text
D^(M/4) 2^(9M).
```

This price is uniform in q=x/D. In particular it fits
the actual shifted depth and coefficient allowance.
On the cofinal band q<251/2000<1/7, rho<1/7 as well.

## Every short contact pair has the wrong quotient

Let H_M be the first M coefficients (1), and assume
L+2<M. If U,V are polynomials of degree at most L,
V nonzero, with VH_M-U=0 mod z^M, then

```text
VP-UQ=0 mod z^M.
```

Its degree is at most L+2<M, so it is zero identically.
Every such pair therefore represents F. At q its
nonzero evaluated quotient is negative by (2); if V(q)=0,
it already fails strict relative escape.

To see directly why the relative inequality is impossible,
extend the positive finite sequence (1) by holding its last
coefficient constant. This extension still has ratios in
[1,2], starts at 1 and has a positive convergent series
F_+(q)>=1 for q<1/2. Contact gives

```text
|V(q)F_+(q)-U(q)|
 <=N(V)(2q)^M/(1-2q).
```

Strict relative escape would make U(q)/V(q)>0, contrary
to (2). No height restriction on U,V was needed for
this failure.

If a common z^v is first cancelled, the degree and contact
bounds become L-v and M-v. The determinant comparison
still has the same positive gap M-L-2, so the quotient
remains F. Any further common-factor cancellation changes
neither that quotient nor its negative value. This control
therefore defeats every short relative supplier in the
continuous class, including after those cancellations.

## Consequence for the attempted argument

The relaxed input has long contact relative to its degree,
positive coefficients, ratios bounded between 1 and 2,
and the available coefficient height. Those facts do not
exclude an unstable pole or force a positive value at q.
The exact binary condition is the missing hypothesis;
this construction makes no claim about the binary case.

The finite evidence checks (1)-(3) by rational arithmetic
at M=4,16,64. The displayed argument supplies the unbounded
failure, rather than extrapolation from those instances.
