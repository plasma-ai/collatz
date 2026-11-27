---
name: research/spine_potential/late_source_green/background
desc: "Self-contained pointwise and large-source boundary arguments for the fixed-source fractional Green construction."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# research/spine_potential/late_source_green/background

***

Let T be the shortcut positive Collatz map, s=1/4, alpha=5/4,
a(m)=2^v_3(m+1), and v(m)=a(m)/(m+1)^alpha. Use ordinary time for
this page. The one-step transfer is

```text
(P_s h)(x)=2^(-s)h(2x)+(3/2)^s 1_(x=2 mod3)h((2x-1)/3).
```

The odd guard makes its predecessor an actual positive odd integer.
Finite induction and nonnegative rearrangement give
P_s^t v(x)=sum_(m:T^t(m)=x)v(m)lambda_t(m)^s. Consequently

```text
W(x)=sum_(t>=0)P_s^t v(x),
sum_x W(x)=sum_m v(m)sum_(t>=0)lambda_t(m)^s.             (1)
```

These may initially be extended nonnegative sums. The following boundary
arguments are included self-contained; they are the author-recorded scope
called L7772, without any upgrade of its standing.

The identity A(M)=sum_(m<=M)a(m)<=2M+1 follows from the divisor expansion.
It implies both v in l1 and K=sum_m v(m)m^(-s)<infinity. If an endpoint x
is not periodic, a source reaches it at most once; positive carry gives
lambda_t(m)^s<=(x/m)^s and hence W(x)<=x^s K. If x is periodic with
cycle coefficient rho, the affine return x=rho*x+B has B>0, so rho<1.
All returns of any source then form a geometric sequence, giving
W(x)<=x^s K/(1-rho^s). Thus W is finite at every endpoint and
W=v+P_s W pointwise. This does not establish sum_x W(x)<infinity.

Dyadic summation gives, for integer M>=1,

```text
sum_(m>=M)v(m) <= 4 M^(-s)/(1-2^(-s)).                  (2)
```

Using lambda_t(m)<=(3/2)^t therefore proves

```text
sum_(t>=0)sum_(m>=2^t)v(m)lambda_t(m)^s
 <= 4/[(1-2^(-s))(1-(3/4)^s)] < infinity.               (3)
```

The remaining late part m<2^t is precisely the original L7773 target.
If the total M0=sum_x W(x) were finite, every source would have
F_s(m)<=M0/v(m), and its first coefficient-stopping time would be at
most F_s(m), hence at most M0(m+1)^(5/4). No such M0 is known here.

The complete-period fair moment is
2^(-t)sum_(m=1)^(2^t)lambda_t(m)^s=phi^t, where
phi=[2^(-s)+(3/2)^s]/2<1 by strict concavity. It cannot be substituted
for a fixed source at a late horizon. For t>=1,
||P_s^t||_(l1->l1)=(3/2)^(st),
attained by the all-odd source 2^t-1, but its prescribed initial v-price
times that prefix, raised to the fourth power, is (3/64)^t. A moving
unit-atom norm obstruction does not refute the one fixed-v Green series.

For the size renewal let G(x)=sum_(0<=t<tau(x))lambda_t(x)^s and
U=sum_(n>=0)P^n v. Its exact partition gives M0=<U,G>, with extended
nonnegative values, and U is the minimal nonnegative solution of
U=v+PU. Since every renewal time is an actual ordinary time, U(x)<=W(x)
at each endpoint, so U is pointwise finite. The global condition M0<infinity
is equivalent to existence of u>=0 with u>=v+Pu and <u,G><infinity:
finite iteration makes every such u dominate U, while U itself supplies
the converse. Likewise sum_n ||P^n v||_1<infinity is a sufficient condition
for coefficient stopping and hence the qualified L529 consequence. Neither
that sampled aggregate condition nor its strict weakness relative to M0
is established here.

The full renewal Green sum has exact core values. With
a0=2^(-s), b0=(3/2)^s, and r=a0*b0=(3/4)^s,

```text
Psi(1)=(1+b0)/(1-r),  Psi(2)=(1+a0)/(1-r).
```

At the first actual renewal h in {1,2}, finite sampled sums split as
sum_(n<h)L_n+L_h sum_(j=0)^(J-h)L_j(x_h) when h<=J; if h>J the
original finite sum is retained. Cutting an R-segment when its ordinary
orbit first reaches 1 changes the sampled object. Diagnostics that freeze
there are killed sums and cannot be used as decay estimates for the full
renewal mass.

For the native minus control, 5,7,10 is a cycle with coefficient 9/8;
the positive-cycle contraction argument fails. For native five,
[(1/2)^(1/4)+(5/2)^(1/4)]/2>1 and the large-source base is (5/4)^(1/4)>1.
For example (5/2)^(1/4)>5/4 and (1/2)^(1/4)>4/5 already prove the
first strict inequality. These arithmetic losses are retained throughout
the [[research/spine_potential/late_source_green/_index|source-paid replacement sketch]].
