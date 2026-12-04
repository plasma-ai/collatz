---
name: theory/models_computation/unit_return_trace/L8135_finite_arithmetic_certificates/_proof
title: "Exact finite arithmetic correction obstructions — proof"
desc: "Argument, exact scope and controls for the stated proposition."
created: "2026-10-27T21:42:00Z"
updated: 2026-10-27T21:59:39Z
---

# Exact finite arithmetic correction obstructions — proof

***

All witnesses are nonnegative dependencies of genuine integer edge or incoming-flow rows. For rows A_i, a positive total of weights c_i>=0 with sum c_i A_i=0 forbids A_i v>0 for every i: their weighted sum would be simultaneously positive and zero. The evidence checks the exact rational dependence from its complete support, without using an LP success flag.

## Forward feature classes

At H=255,1023,4095 use all odd 3<=n<=H, with internal edges whose targets are also in that interval. Binary features comprise bit length, popcount, trailing ones, the counts of every nonzero width-W word in the finite binary string padded by W-1 zeros at both ends, and four moments: highest occupied position, sum of occupied positions, sum of their squares, and sum of distances between pairs of occupied positions. Leading and trailing padding are part of the definition.

| H | W | retained support |
| --- | --- | --- |
| 255 | 4 | 14 |
| 255 | 6 | 35 |
| 1023 | 8 | 118 |
| 4095 | 8 | 131 |

No linear combination of the specified features strictly decreases on all internal edges of the respective graph. The claim does not include a logarithmic feature, and makes no inference for width ten from an unavailable larger certificate.

For a completely additive function F(n)=sum_p c_p v_p(n), exact edge dependencies at H=255 and H=1023 have supports 15 and 26. Adding bit length, popcount and trailing ones gives complete certificates with supports 26 and 36. These mixed certificates do not include the full window/moment class. Primes above H do not affect these nodes. In particular no completely additive function strictly decreases on every internal edge at any H>=255.

## Incoming polynomial classes

Here the domain is the odd integers 3<=n<=H prime to three. A positive incoming-flow certificate requires g(y)>0 and g(y)-sum_{Tn=y}g(n)>0. There is no such g quadratic on each class modulo 9 at H=255 (19-row certificate), nor cubic modulo 27 at H=1023 (56 rows). Even allowing an independent cubic on every dyadic band [2^j,2^(j+1)) and class modulo 27 fails at H=1023 (32 rows: 8 weight rows, 24 drift rows).

The checker reconstructs the Bernstein basis from H, modulus and degree, then checks all coefficient balances over the rationals. Exact positive coefficients for ordinary and bandwise cubics modulo 27 at H=255 are retained as controls on the finite claim. At larger heights, a positive incoming certificate would restrict to a certificate on the old domain: removing new positive incoming terms only improves the old inequalities. Thus each obstruction persists whenever its function family restricts to the certified old family.

Separate weak-monotonicity dependencies include every internal edge and have strictly positive weights. Their ranks are dimension minus one for quadratics modulo 3 at H=255 and modulo 9 at H=1023. Constants lie in the kernel; the rank and positive dependence show they are the whole monotone cone in those finite tests.

All these arguments obstruct particular finite descriptions. They neither close the open Green moment nor exclude a Collatz cycle.
