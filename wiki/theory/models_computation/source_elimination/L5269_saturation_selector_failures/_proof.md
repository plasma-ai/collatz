---
name: theory/models_computation/source_elimination/L5269_saturation_selector_failures/_proof
title: "Proof: greedy and fixed-width saturation failures"
desc: "An infinite family defeats full odd-tail saturation at every budget, and a complete finite witness defeats the last-two-position repair."
tags: []
sources: []
created: 2026-10-27T03:40:00Z
updated: 2026-10-27T03:40:00Z
---

# Proof: greedy and fixed-width saturation failures

***

This is an author-recorded proof. All integer operations and stated scopes are exact.

[[theory/models_computation/source_elimination/L5268_complete_even_budget_minimum/_index|L5268 defines the complete minimum and recurrence]].

Let G be the complete F recurrence with only the last position j=v retained before Ebar. For
every integer j>=0 set

    n=111+26244j, R=n+1,
    z=167+39366j=T(n), h=103+24576j.

Both n and h are canonical odd integers, h<n, and rho(z)=R. No forward
rank payment has occurred. The inverse word

    W=Ebar Ebar Obar Ebar Obar^4 Ebar Obar^3

has four Ebar and eight Obar and sends z to h. Its exact constant/slope
pairs are

    (167,39366),(334,78732),(668,157464),(445,104976),
    (890,209952),(593,139968),(395,93312),(263,62208),
    (175,41472),(350,82944),(233,55296),(155,36864),
    (103,24576).

Every Obar numerator has both coefficients divisible by 3; every state
is positive for j>=0. These identities prove uniform literal legality and

    F_4(z)<=104+24576j<112+26244j=R.                          (3)

The greedy rule takes the unique initial Obar to n. Since 3|n, every
2^e n is divisible by 3 and has no legal Obar; for e>=1 it is also even.
Thus G_d(z)=R for EVERY d>=0. This defeats greedy comparison of complete
minima, not merely same-continuation numerical dominance.

At j=0, a complete additional check excludes every paying word of the
form Obar^j Ebar^e Obar^k with e>=1 and arbitrary clocks. There are only
55 possible odd heads below 111. A noncanonical head with smaller rank
can be replaced by its canonical head by appending Obar letters, so it
does not escape this same one-block word form. From each candidate, run the unique initial odd
forward run to its first even value, then the strictly decreasing even
run, testing the two possible targets 167 and 111. No head reaches either.
This is complete without any a priori e,k cap. Pure Obar gives rank 112.
Several separated doubling blocks are essential to this payment.

A second proposed shortcut keeps only positions with at most one remaining
Obar before every Ebar. The exact input z=59273317,d=8
refutes it: full F_8=15400960, while this last-two-position rule gives
59273318. The profitable head is 15400959. The missed interruption is
deeper in the recursion, not on this starting root's empty Obar chain.
