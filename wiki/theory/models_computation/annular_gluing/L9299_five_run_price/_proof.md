---
name: theory/models_computation/annular_gluing/L9299_five_run_price/_proof
title: "Proof of five-run finite payment"
desc: "A logarithmic source clock, original-weighted carry packing, and exact coefficient elimination pay the whole restricted excursion."
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# Proof of five-run finite payment

***

Write p for the actual positive odd source, q for its first-smaller
endpoint, d=p-q>=2, t=sigma, x=2^A/3^t, and E=C/3^t.
Thus xq=p+E and x>1. Let L=log2(p+1). The
[[theory/models_computation/annular_gluing/L9297_burst_source_clock/_index|source-clock theorem]]
forces a finite endpoint and gives ell_j<=40L and t<=435L+3.
An empty body satisfies these bounds directly, and its carry is zero.

The target weighted carry inequality is E<=2d-1. If it holds, then

    p^3-xq^3=p^3-(p+E)(p-d)^2
      >=p^3-(p+2d-1)(p-d)^2
      =p^2+d[(p-d)(3d-2)+d(d-1)]>p^2.

Hence t<=p suffices for CP. We first prove weighted carry.

## Infinite parameter cutoff

Suppose weighted carry fails and p>=2^20. The center bound and falling-tail
estimate in [[theory/models_computation/annular_gluing/L9298_burst_carry_packing/_index|L9298]] give

    c_*<=2(80L)^(133/10),
    E<=H_0=6(80L)^(133/10),  d<(E+1)/2.

For p>4(H_0+1), q>7p/8 and

    0<ln x<x-1=(E+d)/(p-d)<3H_0/p<1.

Also x<2 implies A<=2t, since 3^t<2^(2t). Thus
max(A,t)<=2t<=1024L. Apply
[[../library/rhin_1987_pade_effective_measures/proposition|Rhin's published Proposition, display (7), with u_0=0,u_1=A,u_2=-t]]
to obtain

    (1024L)^(-133/10)<=ln x<18(80L)^(133/10)/p,
    p<18(81920L^2)^(133/10)<18(131072L^2)^(133/10).

The height is at least 2 at a first descent. No asymptotic logarithm bound
is used. To exclude p>=2^512 put h=floor(log2 p), so L<=h+1.
The exact comparisons

    2^5120>28^10(80*513)^133,
    2^5120>18^10(131072*513^2)^133,
    514^266<2*513^266

establish p>4(H_0+1) and contradict the preceding upper bound at h=512.
The last comparison propagates both estimates to every h>=512: their
polynomial right sides grow by a factor below 2 per increment of h,
while the integer-power left sides grow by 2^10. The exponent 266
also controls the smaller exponent 133 in the first comparison.
Thus every possible counterexample lies below 2^512.

## Exact finite coefficient elimination

For p<U put L_0=ceil(log2 U). Compute the exact rational maxima

    c=max_(ell<=40L_0) C_ell,
    r=max_(1<=s<=435L_0+3) 3^s/(2^ceil(log2(3^s))-3^s),
    H=c+4/3+4(c+1)/(3(2^20-1)).

Only admissible burst lengths enter C_ell as defined in L9298.
If U<=2^31 use H=77 instead, from that claim's packing estimate.
Then E<=H. At the actual endpoint 1/(x-1)<=r even if A exceeds
the least exponent giving 2^A>3^t. A weighted-carry counterexample
would satisfy

    p=d+(E+d)/(x-1)<(H+1)/2+(3H+1)r/2.

The next strict upper source bound is the ceiling of this rational
right side. Full comparison of all coefficients in each rectangle gives:

| L_0 | ell max | time max | center argmax (ell,A), ceiling | inverse-gap argmax (t,A), ceiling | H ceiling | new strict source bound |
| --- | --- | --- | --- | --- | --- | --- |
| 512 | 20480 | 222723 | (16266,25781), 39279 | (190537,301994), 15502073 | 39280 | 913387962284 |
| 40 | 1600 | 17403 | (665,1054), 22908 | (15601,24727), 54961 | 22910 | 1888705265 |
| 31 | 1240 | 13488 | (665,1054), 22908 | (12941,20511), 5186 | 77 | 601607 |

The code uses the exact fractions, not these displayed ceilings. The last
bound is below 2^20, contradicting the proposed counterexample's domain.
This is a finite coefficient certificate with an separately justified
infinite-range reduction, not enumeration of finitely many burst parameters.

For every odd 3<=p<2^20, the retained native scan follows the actual orbit
until its first descent, with a failing cap of 10000 steps, and checks
C<=(2(p-q)-1)3^t. All 524287 sources pass. This completes weighted carry.

For p>=2^20, in a dyadic band h>=20 the duration obeys

    t<=435(h+1)+3<2^h<=p.

The strict inequality holds at h=20 and propagates under doubling.
The initial algebra gives CP. For p<2^20,
[[theory/models_computation/annular_gluing/L9290_cubic_finite_horizon/_index|L9290's full native first-descent check]]
already supplies CP, including the two duration exceptions p=27 and 31.
This proves the whole statement, including q=1.

## Consumer, integrality and verification record

Each excursion uses its actual source and transported coefficient. The
[[theory/models_computation/annular_gluing/L9288_cubic_excursion_consumer/_index|L9288 consumer]]
pays its duration, height and endpoint at scale lambda with lambda*p>=3.
Consecutive qualifying descents retain lambda; their boundary potential
ceil(4lambda*p^3)+8floor(log2 p) falls by at least t. There is no
replenishment of the original m bank at burst or record-low boundaries.

The proof consumes positive-integer divisibility and source-size separation
in L9297 and L9298. The rational native word (12)^7 2^3 has
p=141723075/1015513, q=p-2 and E=440179919/129140163>3,
so weighted carry fails without integer integrality. Native 3n-1 cycles
have a vanishing dividend in the source-clock proof; native 5n+1 has
no valuation-2 tail contraction. Their nonzero affine defects do not
supply time credit.

The proof and certificate are author-recorded, tier 0, with Rhin's
published theorem consumed at its recorded source standing. The entry
point checks the infinite-cutoff integer comparisons, all coefficient
rectangles, native WC and CP below 2^20, and complete two-run/five-run
source fixtures. No independent review or formal verification is claimed.
