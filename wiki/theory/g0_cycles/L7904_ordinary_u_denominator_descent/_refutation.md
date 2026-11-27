---
name: theory/g0_cycles/L7904_ordinary_u_denominator_descent/_refutation
desc: "Two exact ordinary-U rational sources and a complete finite minimum reduction disprove denominator-only half descent."
tags: []
sources: []
created: 2026-10-27T12:05:14Z
updated: 2026-10-27T12:05:14Z
---

# theory/g0_cycles/L7904_ordinary_u_denominator_descent/_refutation

***

Use the two words in `mirror_controls` in the retained input
`wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/assets/joint_sources.json`.
For each word w, define its unit rational values explicitly by
$$x_i=\frac{\rho(\operatorname{rot}_i w)}{(2^a-3^t)(2^a+3^t)},\qquad
\rho(w)=\sum_j3^{|w|-1-j}2^{\sum_{k<j}w_k}.$$
This specifies every value without a discovery search.

| reduced denominator d | t | a | D | M | minimum x | S_0 | U_0 | maximum H |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 125 | 37 | 59 | 126176846412426125 | 1026744658194420851 | 899/125 | 109473/125 | 67 | 6 |
| 251 | 25 | 40 | 252223018333 | 1946800237219 | 1445/251 | 101777/251 | -3 | 6 |

The checker verifies every source recurrence and exact exponent,
primitive period 2t, nonconstant H, and a<2t. Every x_i has reduced
denominator exactly d; every U_i is integral; every S_i still has
denominator d. Moreover d|D and gcd(d,M)=1. Multiplication by d
produces one complete ordinary positive 3x+d source.

It remains to exclude a t-word target at that same forcing. If m
is the smallest odd value in such a target, multiplication of its
t equations implies
$$2^a=\prod_{i<t}\left(3+\frac d{y_i}\right)
 \le\left(3+\frac d m\right)^t.$$
Thus m is at most the largest integer B satisfying
$$2^a B^t\le(3B+d)^t.$$
The right side after division by B^t decreases strictly with positive
B. Exact doubling and bisection, with the inequalities checked at
B and B+1, give B=6220 for d=125 and B=7985 for d=251.

For every positive odd m<=B, the evidence iterates the ordinary
3x+d map for at most t steps and sums its exact valuations. It
rejects a trajectory only if it falls below m or its sum exceeds a.
Neither rejection can discard a cycle represented by a t-word of
total a starting at its minimum. At t steps it tests both return
to m and exponent total a, including repeated shorter cycles.
There are no accepted minima in either case. This is a complete
half-cell exclusion, not a capped orbit search.

Therefore both words satisfy every antecedent of the stated claim
and fail its conclusion. The computation establishes these two
finite instances only. Ordinary S and U jointly, as required by an
ordinary literal unit source, have not been tested away.
