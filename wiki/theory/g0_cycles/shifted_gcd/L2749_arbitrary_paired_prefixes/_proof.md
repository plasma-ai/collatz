---
name: theory/g0_cycles/shifted_gcd/L2749_arbitrary_paired_prefixes/_proof
title: "Arbitrarily long paired crossing prefixes"
desc: "Author-recorded argument for L2749."
tags: []
sources: []
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# Arbitrarily long paired crossing prefixes

***

The rational inputs 67/171 and 194/171 follow initial words (4,1)
and (1,4), reaching 11/19 and 12/19. Thereafter their words
(4,1,1,1,4) and (1,1,4,4,1) repeat exactly. Direct substitution proves
each rational row. The five cyclic values are
27/19,11/19,8/19,12/19,18/19 with exponent word (4,4,1,1,1).

Choose a positive ordinary z by CRT with

    z=67/171 modulo 2^(4N),       z=1 modulo 5.

The corresponding upper input is 8z-2. Each of the first N rational
steps consumes at most four binary digits. Substitution therefore makes
every integer row divisible by its exact permitted power of two; the
physical numerator after that division is odd. Both u and n=14u-5 are
positive at every integer row, and coprimality with five propagates.
A sufficiently large representative ensures positive initial inputs.
Finally 5/3<2<5/2, so the pair is the strict level-one crossing.
The shared replay checks N=1,2,5,10,100,500; CRT proves all N.

These paths have not been claimed closed. The coupled infinite-path
exclusion and these finite prefixes coexist because the return argument
consumes unbounded precision and uses ordinary integrality.
