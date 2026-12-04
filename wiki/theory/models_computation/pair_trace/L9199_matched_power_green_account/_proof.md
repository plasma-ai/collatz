---
name: theory/models_computation/pair_trace/L9199_matched_power_green_account/_proof
desc: "Positive inverse paths and cycle repeats prove pointwise finiteness; carry gives strict surplus and Tonelli exposes its unpaid cost."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/models_computation/pair_trace/L9199_matched_power_green_account/_proof

***

Fix 1<p<2, beta=2-p. The guarded inverse branch of valuation a>=1 is
z=(2^a x-1)/3, admitted when 2^a x=1 modulo 3. For positive odd x,
every admitted z is positive and odd, and 3z+1=2^a x forces the exact
valuation a. Hence

```text
(Q_p W)(x)=sum_(a>=1,2^a x=1 mod3)(3/2^a)^p W((2^a x-1)/3)
```

retains the affine carry and every inverse guard. It is not an
affine-free approximation. Expanding its powers gives

```text
W_p(x)=sum_(y,n:S^n y=x)c_n(y)^p.                       (1)
```

For any positive path, affine carry gives c_n(y)y<=S^n(y). Put
C_p=sum_(y positive odd)y^(-p)<infinity. If x is noncyclic, each
source reaches it at most once, so W_p(x)<=C_p x^p. If x lies on a
cycle of period t, the affine return equation x=rho*x+b, b>0,
gives 0<rho=c_t(x)<1. A source that reaches x has a unique first hit
and then one hit every t steps, with successive clocks multiplied by
rho. Thus

```text
W_p(x)<=C_p x^p/(1-rho^p)<infinity.                    (2)
```

This bound allows every possible positive cycle; no convergence to 1
is assumed. Tonelli and pointwise finiteness give Q_p W_p=W_p-1.

For each admitted branch put c=3/2^a. Since c*z=x-2^(-a),
c^2 z^beta=c^p(x-2^(-a))^beta. Therefore, for V_beta=x^beta W_p,

```text
V_beta-PV_beta
 =x^beta+sum_a c^p[x^beta-(x-2^(-a))^beta]W_p(z)
 >=x^beta>0.                                          (3)
```

All sums are finite by (2) and Q_p W_p=W_p-1. Summing the original
inverse-square cost, Tonelli gives the equality of extended
nonnegative sums

```text
sum_x V_beta(x)/x^2
 =sum_x x^(-p)sum_(y,n:S^n y=x)c_n(y)^p
 =sum_n sum_y L_n(y)^(-p).                             (4)
```

This proves the asserted identity, not its finiteness.

For the Haar identity on Z_3, a fixed a has guard of measure 1/3.
The map x -> (2^a x-1)/3 carries that guard uniformly onto Z_3.
Thus, for nonnegative W,

```text
integral Q_p W dm
 =(1/3)sum_(a>=1)(3/2^a)^p integral W dm
 =Z_p integral W dm,
Z_p=3^(p-1)/(2^p-1).
```

Iteration from 1 gives integral Q_p^n 1 dm=Z_p^n. Haar integration
and weighted positive-integer sampling in (4) are different operations.
The countable set of positive integers has Haar measure zero, so Haar
integrability alone supplies no bound for (4).

## Controls and remaining scope

The 3x-1 inverse gives c*z=x+2^(-a), reversing the carry comparison
in (3). Its odd cycle 5 -> 7 -> 5 has clock 9/8 and normalized
completion L_(2r)(5)=5(8/9)^r tending to zero. Its normalized squared
mass increases by 81/64 per cycle; it is not a positive finite-limit
completion of the plus-map type.

For 5x+1, the ordinary odd cycle 1 -> 3 -> 1 has clock 25/32.
The synchronous squared diagonal is 1/4+(25/4)/5=3/2. Its odd-map
Haar multiplier is 5^(p-1)/(2^p-1)>1 for 1<p<2, so its Green
series has infinite Haar mean. This says nothing by itself about its
weighted positive-integer cost and proves no five-map divergence.

The noncyclic/first-hit argument in (2) is the same elementary
positive-source domination that appears in earlier Green constructions.
The additional statement here is the strict squared-clock account (3)
and its exact cost (4). Rate-free trace decay, time summability of the
trace and a fixed exponential rate are distinct pending estimates.
All claims are author-recorded.
