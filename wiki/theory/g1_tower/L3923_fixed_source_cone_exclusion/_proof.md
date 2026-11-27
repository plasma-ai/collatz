---
name: theory/g1_tower/L3923_fixed_source_cone_exclusion/_proof
desc: Complete trajectory and boundary-forest reductions certify the infinite cone exclusion.
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g1_tower/L3923_fixed_source_cone_exclusion/_proof

***

Trace each positive odd u<871 until a repeated value. The retained
checker verifies that every repeat belongs to the known cycle 1,2
and that the largest visited value is 125252. This covers every
later time by periodicity. An even u<871 first halves, staying below
871, until it reaches one of the covered odd sources. Thus the same
maximum bounds the complete trajectories of all positive u<871.

For j>=8, a cone bank is at least 256*871=222976, above 125252.
At j=0 there is only 871. For j=1,...,7 enumerate the positive odd
c satisfying 115(c+1)<227*2^j. Together these give exactly 247
cone points. The complete smaller-source trajectory union meets
none of them. This proves the statement for every j and every clock.

A second author check uses the first-hit boundary
I={u odd: 581<=u<871}, with 145 sources. Follow each source's
excursion above 871 to its next return below 871. All return; the
union contains 544 vertices, has maximum 125252 and longest
excursion 81. Every visit above 871 from any smaller source belongs
to one of these excursions, by taking its last exit from below 871.
The forest is disjoint from the same 247 low cone points, and its
maximum excludes all higher ones. Both constructions are executed
by the [[research/spine_potential/g1_tower_kill_l527/coupled_source_descent/occupied_source/stopped_pressure/evidence/_index|retained checker]]. Neither check
is an independent review, nor a termination claim for arbitrary sources.

## Consequence for deep blocks

[[theory/g1_tower/L3909_deep_block_odd_budget_barrier/_index|L3909]]
separately supplies the following conditional application: at any
actual full prefix of 871 formed from 1^D0, D>=3, and 1^D010,
D>=4, no smaller incoming head exists. If the original has s odds,
heads with S<=s are excluded there. A head with S>s passes, after
its first s reverse odds, through an integral bank in
K_(112/115). In unshifted coordinates it is 2^j*871+c with
0<=c<(227/115)*2^j-1. At j=0 it is 871; at j>=1 it is odd,
so c is positive odd. A smaller donor to the endpoint would therefore
reach a member of the excluded cone. Heads starting with forward
evens may first be shortened to a smaller odd source.

The endpoint T^11(871)=8383 is one such complete prefix. This
application consumes L3909, but the cone-exclusion statement itself
does not. The source eventually leaves this grammar and reaches
797 at clock 35; 531 is a smaller source there. No H1 conclusion
follows, and other bank geometries remain unrestricted.
