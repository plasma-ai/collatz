---
name: theory/g0_cycles/nonlinear_supported_generation/L9114_rational_cover_hard_instance/_proof
desc: "A rational cycle above5 has no smaller same-ratio target in the denominator classes of dyadic affine chains or quadratic identity covers."
tags: []
sources: []
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:10:00Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9114_rational_cover_hard_instance/_proof

***

The carry recurrence C ->3C+2^A computes C_w=319 and D=2^8-3^5=13.
The displayed five states follow literally and close. The source is
primitive, all states exceed5, and its maximum is557/13.

A dyadic affine image of a denominator-13 rational has denominator dividing
13 times a power of2. Every rational periodic fixed point of a positive
exponent word has odd denominator, since it equals C/(2^A-3^l). Thus any
periodic image has reduced denominator dividing13, also after a finite
chain of such transfers. Its odd states below557/13 are exactly n/13 for
odd integers 1<=n<557. Their map is

    n -> (3n+13)/2^v2(3n+13).

The [[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/evidence/_index|complete finite functional graph check]] follows
every one of the278 vertices until it exits or repeats. The only cycles
are(1) and(13), giving rational fixed points1/13 and1 with ratios4 and2.
This is a complete finite graph, so it covers all periods and windings.
It also excludes a smaller nontrivial target with an entry>1 even when
its clock may change, within this denominator class.

For a dyadic quadratic boundary the same argument gives denominator
dividing169. Every smaller odd state is n/169 with odd1<=n<7241. The
complete3620-vertex graph has exactly the four cycles in the statement;
their complete state lists are reconstructed, not read from a success
cache. Their ratios are8/3,4,44/23,2, none equal to8/5.

For the clock implication, compose the functional identities around any
number of source traversals. Center the complete maps at X,Y. A quadratic
H satisfies

    H(X+rho*z)-Y=sigma*(H(X+z)-Y).

Since rho>0 and rho!=1, comparison of powers gives
H(t)=Y+c*(t-X)^2 and sigma=rho^2. Thus target length and exponent sum
are twice the complete source clock, preserving its ratio. This is also
the degree-two case of
[[theory/g0_cycles/nonlinear_supported_generation/L9102_rational_word_intertwiner/_index|L9102's rational-identity classification]].
The graph therefore excludes any such smaller target. Pointwise matching,
non-dyadic coefficients and higher degrees are outside this conclusion.

**Verification.** The finite graphs and exact bridge are author-recorded.
Source divisibility D|C fails here; neither this proof nor denominator
clearing supplies a positive ordinary integer countercycle.
