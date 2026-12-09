---
name: theory/spine_potential/paid_excursion/L8993_reinjected_finite_orbit_census/_proof
desc: "Proof of L8993."
tags: []
sources: []
created: 2026-10-28T02:25:59Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/paid_excursion/L8993_reinjected_finite_orbit_census/_proof

***

Let N(X) count states of the stated finite segment. For k>=1, words
of length k with more than 31k/50 odd letters number at most
2^(24k/25). Indeed the binomial generating function with ratio 31/19
bounds their number by
(50/19)^k*(31/19)^(-31k/50), and

    50^50 < 2^48 * 19^19 * 31^31.

The length-k parity bijection counts at most this many exceptional
starts in {1,...,2^k}. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) For a nonexceptional start n<=2^k, the
elementary affine estimate is T^k(n)<2*3^(31k/50): its homogeneous
part is at most 3^o, and all odd injections contribute at most
(3/2)^o-1. Nonterminal starts inject into their distinct time-k
endpoints in this same orbit. L6000 gives N(Y)<=8Y^(39/40) for
real Y>=1 by rounding up its dyadic bound. Thus the nonexceptional
nonterminal contribution is less than

    16*3^(1209k/2000) < 16*2^(24k/25),

where the final inequality follows from 3^1209<2^1920. There are
at most k terminal indices. The inequality k<=2^(24k/25) follows
from k=1,2 and (k+1)/k<=3/2<2^(24/25) for k>=2, certified by
3^25<2^49. If k>L, the whole segment has at most k states instead.
Adding the three contributions proves the dyadic bound. For k=0 the
count is at most one. With k=ceil(log_2 X), the dyadic bound is
at most 18*2^(24/25)*X^(24/25)<36X^(24/25).

Distinct positive integer states and the same finite-orbit endpoint
injection are essential. Repeated cycles do not meet the hypotheses.
For multiplier five no threshold between 1/2 and log_5 2 exists,
so this proof supplies no analogous exponent for that map.
