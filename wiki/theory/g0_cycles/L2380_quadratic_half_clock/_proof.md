---
name: theory/g0_cycles/L2380_quadratic_half_clock/_proof
desc: "The unique even clock for omitted parity totals carries both source states and the full conductor. Argument and exact scope."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2380_quadratic_half_clock/_proof

***

Write w=(e_0,...,e_(K-1)), A=sum e_i, Delta=2^A-m^K. The rational source is
x_i=b*rho_i/Delta, where rho_i is the sum of m^(K-1-j)2^(e_i+...+e_(i+j-1))
over 0<=j<K, with cyclic indices. Direct composition gives
2^e_i*x_(i+1)=m*x_i+b. Every reduced denominator divides Delta, which is
prime to 2m; the odd phases have odd numerator. These identities retain one
closed source, not independent endpoints.

At a cut w=uv with totals (k,a) for u, put C(u)=sum m^(k-1-j)2^(prefix_j).
The exact system is

```text
2^a y-m^k x=b C(u),
2^(A-a) x-m^(K-k) y=b C(v),
determinant = m^K-2^A.
```

Let M mean z -> mz+b and D mean z -> z/2. The three clocks group the same
literal cycle as MD^e, as (M?)D, or as individual M,D ticks. Their lengths
are K,A,K+A. Exactly one is even when K,A are not both even. A tick has
counts (mu_j,delta_j) and sends z to (m^mu_j*z+b*mu_j)/2^delta_j.
For r=L/2, let c_j,s_j count M,D in the r ticks starting at j. Define

```text
h_j=c_j-K/2,  g_j=s_j-A/2,
a_j=m^max(h_j,0) * 2^max(-g_j,0),
b_j=m^max(-h_j,0) * 2^max(g_j,0),
S_j=a_j z_j+b_j z_(j+r).
```

On the K-clock h=0; on the A-clock g=0; on the fine clock h=-g. Consequently
one coefficient is 1 and the other is d^t*sqrt(d) for an integer t>=0. Both
coefficients are units in O=Z[sqrt(d)][1/(2m)]. Opposite half windows negate
h,g and exchange a,b, proving S_(j+r)=S_j.

The changes in c,s give the identical multipliers

```text
lambda_j = a_(j+1)*m^mu_j/(2^delta_j*a_j)
         = b_(j+1)*m^mu_(j+r)/(2^delta_(j+r)*b_j),
Q_j = b*(mu_j*a_(j+1)/2^delta_j
       +mu_(j+r)*b_(j+1)/2^delta_(j+r)),
S_(j+1)=lambda_j*S_j+Q_j.
```

Telescoping over r ticks gives product lambda_j=Lambda. The full iterated
forcing is in O, so (1-Lambda)S_j is in O. Since

```text
theta=2^ceil(A/2)*(1-Lambda),
N(1-Lambda)=1-Lambda^2=Delta/2^A,
```

the conductor and its norm follow. This retains the full affine forcing.

Conjugation fixes the coefficient 1 and negates the other coefficient.
Thus S_j and sigma(S_j) recover both z_j and z_(j+r) by addition and
subtraction and division by units of O. If S_j is in O, each recovered
rational state lies in Z[1/(2m)]. Its denominator also divides Delta, so it
is an integer. Following the tick map recovers the entire ordinary source.
The converse is immediate from the coefficients. This is exactly where
ordinary integrality enters.

Finally suppose m=3,b=1 and all states are positive. Put X=a_j*z_j,
Y=b_j*z_(j+r). The two actual half arcs give
Y=Lambda*X+c and X=Lambda*Y+c' with c,c'>=0. The full positive return
forces 0<Lambda<1. Hence Lambda<=Y/X<=1/Lambda and
|X-Y|/(X+Y)<=(1-Lambda)/(1+Lambda). Since sigma(S_j)=+-(X-Y), this proves
the strip. For positive minus-map cycles Lambda>1; the corresponding
strip uses |1-Lambda|. Neither inequality excludes those genuine controls.
