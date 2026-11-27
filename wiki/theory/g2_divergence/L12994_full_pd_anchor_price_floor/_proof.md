---
name: theory/g2_divergence/L12994_full_pd_anchor_price_floor/_proof
title: "Primitive-coordinate proof of the anchor price floors"
desc: "The full-pd bound controls the dyadic coordinate of a primitive comparison but leaves logarithmic windows open."
tags: []
sources: []
created: 2026-10-30T04:36:36Z
updated: 2026-10-30T04:36:36Z
---

# Primitive-coordinate proof of the anchor price floors

We prove [[theory/g2_divergence/L12994_full_pd_anchor_price_floor/_index|L12994]] at
author standing. Set Z_i=X_i+1. Across an odd step Z is multiplied by3/2;
across an even step it maps to (Z+1)/2. Consequently q_i=Z_i/P_i is
unchanged at an odd step and increases by1/P_i at an even step.

## The first even injection

Write Z_t=2^d m with m odd and d>=1. There are exactly d initial odd
steps, followed by an even step. At u=t+d+1 the old and new values are

    P_u q_t=3^d m/2,
    P_u q_u=Z_u=(3^d m+1)/2.

Their primitive comparison triple is (3^d m,-(3^d m+1),1), with common
scalar1/2. The middle coordinate is prime to3 and has dyadic valuation e+1,
where e=v2(Z_u). Thus the full price is

    Jstar=non6(m) Z_u/2^(e+1).

Full pd gives 3e<=3d+2(d+1)=5d+2. Since non6(m)>=1, this proves the
first price floor. With d bounded it is a positive fixed multiple of X_u,
so this particular adjacent-row constructor cannot deliver a fixed power
saving along unbounded X_u.

## An arbitrary distinct comparable window

Let L=u-t>=d and let O count the odd steps. After the even injections,

    A=3^O Z_t,   B=2^L Z_u=A+D.

Distinctness of the two q values implies D>0. The hypothesis P_u q_t>=Z_u/2
is exactly A>=B/2. Put g=gcd(A,B) and e=v2(Z_u). Since v2(A)=d and
v2(B)=L+e>=d, the primitive A/g is odd and B/g has dyadic valuation

    k=L+e-d,   0<=k<=5L/3.

The upper bound uses 3(e-d)<=2L, which is the full-pd inequality at u.
The maximum primitive coordinate is H=B/g. If3 does not divide B/g,
its non6 part is H/2^k and therefore CS/H>=2^(-k). If3 divides B/g,
coprimality makes A/g prime to both2 and3. Its whole size contributes to
CS, so CS/H>=A/B>=1/2. The complete-price identity therefore gives

    Jstar/Z_u=CS/H>=min(1/2,2^(-k))>=2^(-5L/3).

The last inequality uses L>=1. Combining with Jstar<=C_J X_u^eta and
Z_u>X_u gives the stated necessary lower bound on L.

The old value is 3^O Z_t/2^L. Its reduced denominator is exactly
2^(L-d), because the remaining numerator is odd. The leading body gives
the stated upper bound on L-d. These bounds can both hold for logarithmic
L; overlapping necessary bounds do not establish a paid comparison.

## Scope

No ordinary-integrality step is discarded: Z_t is the value on the same
positive integer orbit, d is its actual valuation, and full pd is a
whole-future inequality. The formula does not acquire q_t from a previously
paid original. Nor does it cover rescaled rows or an arbitrary source-weight
construction. Its three-specific dyadic estimate is a price obstruction,
not a convergence argument for three, five, or a signed control map.

This proof is author-recorded and has not received independent examination.
