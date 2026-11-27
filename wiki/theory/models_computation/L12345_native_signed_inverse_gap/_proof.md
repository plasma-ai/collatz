---
name: theory/models_computation/L12345_native_signed_inverse_gap/_proof
title: "Proof of L12345"
desc: "Complete author derivation with original source, all denominator and content costs, and exact control boundaries."
tags: []
sources: []
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T15:55:00Z
---

# Proof of L12345

Author-recorded proof of [the precise statement](_index.md).

Use L12342's normalized contact coordinates at a unit parity order.
Write M=2d, T=2^M, z_j=y_j=x_j/3^o_j and
f_j=e_j/3^o_(j+1). The complete endpoint identity is
N+E_M(2)=T y_M. Let Q0,Q1 be the inverse images of (1,0),(0,1).
For (A,P)=uQ0+vQ1 put
W=F_d(u,v)=N sum_j |A_j|2^j+sum_j |P_j|2^j.
Thus N A(2)+P(2)=Tv. All norms below are the fully refunded
rational norms of that original image, not the pre-clearing integer norm.

## Repair: retain exact high contact and use its sign constraints

For the positive ternary map f_j>=0 in both native representations,
and f_j=0 exactly at even states. Exact high contact reads

    sum_(j=0)^d A_j f_(k-j)=0, d+1<=k<2d.           (D6)

If A has nonnegative coefficients, each j with A_j>0 must have a zero
column: f_(d+1-j)=...=f_(2d-1-j)=0. This is a literal even run of length
d-1, starting at s=d+1-j<=d+1. Ordinary positive integrality gives
x_s>=2^(d-1). The elementary ternary ceiling

    x_s+1 <= (N+1)(3/2)^s

therefore implies 4^d < (N+1)3^(d+1). In particular, once

    4^d > (N+1)3^(d+1),                             (D7)

no high column is zero and no nonzero nonnegative head satisfies (D6).
The stated inequality is a convenient sufficient threshold, not the
sharp necessary threshold. It holds eventually for each fixed N because
4>3. It also holds for the positive 3x-1 controls, whose ordinary
corrections remain positive; no positive normalized-tail assertion is
made for their signed normalized corrections. The analogous 5x+1
growth ceiling has 5^(d+1), which supplies no eventual (D7).

There is a fully paid quantitative version. Let

    a_j=2^j A_j, g_i=2^i f_i,
    r_j=sum_(k=d+1)^(2d-1) g_(k-j),
    r_min=min_j r_j, r_max=max_j r_j,
    t_max=max_(0<=j<=d) 2^(M-j) z_(M-j).

Assume every r_j>0 and the exact endpoint quotient is v>0. Summing
2^k times (D6) gives sum a_j r_j=0. If a_+ and a_- are the positive
and negative weighted head masses, then r_min a_+<=r_max a_-.
The full endpoint identity gives

    T v=sum a_j t_(M-j) <= t_max a_+.

Since N A(2)+P(2)=Tv, the excess W-Tv is exactly twice the sum of
the negative weighted masses in N A and P. Therefore

    W >= T v (1+2N r_min/(r_max t_max)).             (D8)

This bound retains the whole endpoint and all signs. At primitive odd
images its rational coefficient price is exactly the completely refunded
price of L12342; (D8) survives that clearing and content operation.
It also bounds the real quotient minimum with v=1.

For the normalized ternary sequence, each nonzero g_i is at least
(1/3)(2/3)^i, because o_(i+1)<=i+1. Thus under (D7),

    r_min >= (1/3)(2/3)^(2d-1),
    r_max <= t_M-N, t_max=t_M,
    W/(Tv)-1 >= 2N (2/3)^(2d-1)/(3 t_M(t_M-N)).      (D9)

On a hypothetical divergent source, replacing t_M by its finite upper
bound L gives a positive source-dependent constant times (4/9)^d.
This is a lower separation bound, not the required contradictory upper
bound and not a proof of divergence exclusion. Ordinary-channel (D8)
is valid with its actual t_max, which can be much larger; it is not
silently given the normalized bound L.

## Third attempt: sparse exact heads and the full inverse problem

The simplest exact repair of a small late correction uses two signed head
terms. This has a stronger source obstruction than the positivity test.
If a nonzero exact head has precisely two terms at j!=h, (D6) says the
two high columns are proportional. If neither column is zero, their
zero/nonzero patterns coincide. The literal parity words of length d-1
starting at d+1-j and d+1-h are therefore equal.

For any two starts following the same L-letter native parity word, the
integer endpoint identity gives 2^L | x_s-x_t: its multiplier is odd.
Here s,t<=d+1. Under (D7) both starting states are smaller than 2^(d-1),
so their divisible difference is zero. Equal states on one deterministic
path imply actual eventual periodicity. Consequently a hypothetical
divergent ternary source has no exact head with one or two terms beyond
(D7). Three or more signed terms are not excluded by this argument.


## Separate the real price from integer image selection

[The bounded-boundary argument](../../../research/models_computation/native_source_modules/boundary_compactness.md), equation (B6),
supplies the basic real/odd sandwich, reproduced here to identify the
remaining costs.
The refinements are the theta<3nu endpoint selection, the explicit
source-zero inverse-tail lower bound, and extension of the preceding
quantitative signed-excess benchmark to the continuous minimum itself.

At any unit order define

    nu=min_(u in R) F(u,1),
    theta=min_(u odd integer) F(u,1),
    sigma=F(1,0).

The following estimates are exact and use the complete refunded norm:

    nu <= mu <= theta <= nu+sigma.                   (P8)

The function F(u,1) is coercive, convex and piecewise linear. A minimum
occurs at a coefficient-zero breakpoint -Q1_j/Q0_j. Rounding a real
minimizer to the nearest odd integer moves u by at most one, and the
norm triangle inequality proves the last bound. Conversely, change the
sign so v>0. Every odd-image row satisfies
F(u,v)=v F(u/v,1)>=v nu>=nu. If theta<3nu, every minimizer has v=1
and mu=theta: other positive odd v are at least 3. This gives an exact
finite test for when a larger odd endpoint image cannot help.

There is also a source-zero lower bound that prevents free rounding.
In a positive channel write a_j=2^j A_j for Q0. It has
sum a_j=1 and sum a_j t_(M-j)=0. Put delta=t_M-t_d>0. Let S+ and S- denote
its positive and negative head masses. Then S+-S-=1 and
0>=t_d S+-t_M S-, whence S->=t_d/delta. Its tail polynomial evaluates
to -N. Thus

    sigma >= N(1+2t_d/delta)+N
          = 2N t_M/(t_M-t_d).                        (P9)

No opposite bound is obtained. A small real minimum alone therefore
does not certify a cheap integral image.

Finally the previous exact high-row sign balance applies to every real
u with v=1. Indeed F(u,1)=T+2(N times negative head mass plus negative
tail mass), and the endpoint identity forces positive head mass at
least T/t_M. The positive high-row sums force negative head mass at
least min(r_j)/max(r_j) times that. This proves (P1) for nu itself
once the same source-paid no-zero-column condition holds.


A finite bound L for a hypothetical divergent native source is supplied
by [the bounded-boundary argument](../../../research/models_computation/native_source_modules/boundary_compactness.md); the statement above explicitly conditions its final inequality on that bound.
