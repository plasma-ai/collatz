---
name: theory/g0_cycles/shifted_gcd/L11926_narrow_cycle_ordering/_proof
title: "Proof: Narrow cycle ordering"
desc: "Narrow cycle ordering."
tags: []
sources: []
created: "2026-10-29T18:15:00Z"
updated: 2026-10-29T18:20:58Z
---

# Proof: Narrow cycle ordering

***

Write alpha=a/b,beta=3a/(2b), L=min z_i,H=max z_i. Every cyclic phase
exceeds d. If (H-d)/(L-d)<=beta/alpha=3/2, every B input is at most
(H-d)/beta and every A input is at least (L-d)/alpha. Thus the B inputs
precede all A inputs in increasing order. Each branch preserves order.
Moreover H<=3L/2-d/2<3L/2, hence alpha*H+d<beta*L+d: all A images
precede all B images.

With n B letters and m distinct phases, the permutation of increasing
ranks is rank(next)=rank(current)-n modulo m. A primitive cycle forces
gcd(m,n)=1; this explicitly handles the noncoprime-count case.
If b_i counts the first i B letters, then
rank_i=rank_0-(ni-m*b_i). The normalized discrepancies therefore run
through exactly 0,...,m-1. L11914 gives gcd(D,S)=1, using 3-2=1.
Ordinary closure would require D|d. For m=1 positive closure is A and
D=b-a. For m>=2, L11923 gives D>2^(408m-113)>b-a. Both contradict
0<d<b-a. Scaling Z=5z,d=K/5 gives the original-coordinate clause.

The real ordering statement does not require integrality. Integrality
enters at D|d, and cannot be replaced by a rational phase. The changed
offset d=b-a has a fixed point and lies outside the strict offset bound.
No ordering argument is asserted for arbitrary high excursions, and the
positive-three unit does not transfer unchanged to multiplier five.
