---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/filtration_tests
desc: |
  Reconstructed positive value witnesses, two literal excess-index
  counterexamples, and the exact scope of fixed-image precision filtering.
tags: []
sources: []
created: 2026-10-28T08:00:00Z
updated: 2026-10-28T08:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/full_fibers/priced_images/filtration_tests

***

## The smaller sufficient sign condition

For Gamma_V, D and k as in
[[theory/g1_tower/L3320_priced_source_images/_index|L3320]],
project to the two integer evaluations
u=3^(D+k)B(2/3), v=2^k 3^D A(2/3), then take odd saturation E.
Every point of E has an odd rational source lift. Directly checking
u>0,v>=0 retains the nonroot consumer without requiring signs of all
intermediate Abel coordinates. The price is exactly u+v. This is no
claim that the full graph coefficient norm of the lift is small.

At six specified cuts E has row HNF ((1,r),(0,2^W)), W=V+k,
where r=alpha modulo 2^W and alpha=(2/3)^k Phi_2(2/3).
The [finite checker](evidence/_index.md) reconstructs these images,
their positive points and actual legal source lifts.

| Source | D,L | W | Raw positive value-price saving |
| --- | --- | --- | --- |
| Quadratic | 32,56 | 67 | 31.129 |
| Thue | 32,56 | 66 | 32.325 |
| Thue | 64,112 | 127 | 62.630 |
| Thue | 187,264 | 282 | 138.483 |
| Critical, precision imposed | 71,98 | 144 | 72.062 |
| Single defect | 93,174 | 193 | 96.211 |

The Thue D187 point is exactly

$$
\begin{aligned}
u&=281903259819484390688827874779600589245429,\\
v&=15678094651891209657748824716994235061542720.
\end{aligned}
$$

Their sum is 15959997911710694048437652591773835650788149.
Both coordinates and every reconstructed source coefficient are checked
exactly. Clearing the lift's odd denominator and cancelling the known
common evaluated content is legal and fully explicit. The stored point
and source specification suffice to reconstruct the lift from the actual
integral kernel; a large cached list of rational coefficients is unnecessary.

## Literal counterexamples to a single finite congruence

An all-cut equality E=Lambda_W(alpha) is false even for literal
coefficients. The first witness has D15,L28,k3 and prefix

$$
(p,c_p)=(0,1),(1,2),(6,60),(10,64),(12,384),(22,3584),
(23,12288),(29,49152),(34,458752),\ldots.
$$

Its common original precision is W40 and its exact odd-saturated HNF is
((2,569494084976),(0,2^40)), of index 2^41. Here a common factor 2
explains the excess: after division the precision and index exponent
are both 39. This possible repair also fails universally.

A second literal witness, at D20,L38,k3, starts

$$
(p,c_p)=(0,1),(11,30),(12,480),(17,512),(28,3072),
(39,12288),(45,114688),(54,1966080),\ldots.
$$

Its common original precision is W54, but its HNF is
((1,16617735627492970648),(0,2^64)). Its common two-content is zero:
the ten excess index bits survive primitivization. Both witnesses obey
every finite identity 1+sum_(i<j)c_i=2^G_j and the local Mersenne rule.
Their complete saved prefixes contain all intervening support gaps and
clocks needed for these conclusions. The deterministic replay extends
them with clock one and support gaps 20,21,22,...; it recomputes the
image and common precision, not a stored success label. No positive
integer realization is asserted.

## What the fixed-image theorem repairs

[[theory/g1_tower/L3321_fixed_value_filtration/_index|L3321]]
does not assert a single congruence at the initial precision. It proves
that a fixed full-rank image with HNF ((2^a0,r),(0,2^b)) eventually
filters to 2^a Lambda_(W-a)(alpha), where
a=a0+max(0,b-v2(r-2^a0 alpha)). It requires W>=max(a,b).

For the first witness a=1. For the primitive witness b=64,d=54,a=10:
at W64 the effective precision is 54; at W128 it is 118. This is a
fixed, paid scaling, not free recovery of the excess index. The finite
checker verifies exact HNF equality at W64,80,96,128 on both literal
extensions, on twenty additional two-primary lattices at W32,64,96,
and on a compatible bank-eight control at W32,64,128.

For the bare congruence, L3321 proves
2^W/P_W(alpha) tends to infinity exactly when alpha is not a negative
rational. For negative alpha=-a/b with b odd, every positive pair has
2^W<=au+bv<=max(a,b)(u+v). For alpha>=0 rational a fixed positive
ray works. For irrational alpha the shortest lattice vector tends
to infinity; a Gauss basis and positive-box rounding then give escape.
This is a characterization of the missing arithmetic input, not a way
to infer it from formal nonrationality. The actual compatible value
alpha=-Y lies in the negative rational case.

The controls alpha=-8,-4,-8/5 preserve their exact price ceilings.
For alpha=1 the fixed point (1,1) is cheap even though covering the
whole basis need not be. Thus the basis-cost bound is sufficient and
is not a necessary criterion for a positive point.

## Qualitative rank and the remaining target

[[theory/g1_tower/L3309_endpoint_pade_rank/_index|L3309]]
already supplies cofinal rank-two evaluated images for a nonrational
formal source. Its consecutive approximants have determinant c Z^(2D),
which remains nonzero at xi; the retained prefix transport is invertible.
An actual H1 source has arbitrarily long zero blocks between infinitely
many nonzero coefficients. A rational formal series would satisfy an
eventual finite-order recurrence; a sufficiently late zero block would
then force its whole tail to vanish, a contradiction.

This gives cofinal positive points in the value image without proving
cofinal full Abel rank or a strict Abel cone. It gives no price rate,
quantitative spacing or image index bound. L3002's original coefficient
lattice remains a separate problem. The needed continuation is a priced
arithmetic construction using the literal support and clock coupling;
filtering a fixed image is exhausted by the exact theorem above.

**Standing.** Author arguments and finite exact evidence. No cofinal
literal price theorem, L527 solution, or independently certified
keystone is claimed.
