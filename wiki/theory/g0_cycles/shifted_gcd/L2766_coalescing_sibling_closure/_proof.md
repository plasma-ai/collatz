---
name: theory/g0_cycles/shifted_gcd/L2766_coalescing_sibling_closure/_proof
title: "Eventual coalescence and sibling replacement"
desc: "Author-recorded argument for L2766."
tags: []
sources: []
created: 2026-10-27T20:32:49Z
updated: 2026-10-27T20:32:49Z
---

# Eventual coalescence and sibling replacement

***

In this cell n=14U-5 and e=1+v2(21U-5) must be one modulo three. Define
F(U) by the exact ordinary numerator successor. The base set C is:

| l | a |
|---|---|
| 1 | 0, 4 |
| 2 | 0 |
| 3 | 0, 124, 128, 138, 143, 151, 160, 168, 232, 295 |
| 4 | 1050, 1116, 1239, 1256, 1276, 1367, 1372, 1402, 1440, 1447, 1575, 2586, 3420 |
| 5 | 7946, 7951, 8028, 8128, 8202, 8207, 8380, 8424, 8634, 8688, 8762, 8791, 8842, 8847, 8855, 8999, 9167, 9594, 9639, 9679, 9856, 9916, 10108, 10250, 10255, 10408, 10583, 10762, 10767, 11130, 11322, 11356, 12583 |

The 59-state input `assets/pair_level_five_subset.json` in the shared evidence
has complete disjoint dyadic covers: 2118 leaves, nine terminal leaves and
twelve recurrent edges. Its separate replay `util/pair_subset_replay.py`
checks the physical affine row on every cylinder, total mass one and all
edge targets. This includes every positive ordinary input, since each such
input lies in a cylinder of the finite partition. A rejection has a forced
forbidden exponent. The remaining leaves advance both paths by the same
positive number of rows to another state or to an L2758 terminal.

If both paths continue forever, they cannot reach a rejecting leaf or an
odd-level zero-offset terminal. At a coalescence terminal their successors
agree. If no terminal is reached, the finite directed walk eventually stays
inside one recurrent component. On every internal edge of every such component,
the certificate checks strict descent of the positive ordinary maximum of the
two U values. The sole alternate component is a zero-offset singleton whose
self-edge is U ->3U/2; there v2(U) strictly decreases. The graph replay checks
that no other internal edge belongs to that component. These nonnegative
integer ranks rule out an infinite terminal-free walk. Thus both paths,
if infinite, must coalesce at equal clock. No premise that the inputs are on
one cycle was used.

Now the exact identity

    21(64v-15)-5=64(21v-5)

raises the physical exponent by six and gives F(64v-15)=F(v).
For l>=2 and a=64a'+15, the high input of S(l,a) equals
64(8^(l-2)u-a')-15. Replacing it by v=8^(l-2)u-a'
therefore leaves the two future paths unchanged after one row. If the old
high input is a positive ordinary integer, v=(U_high+15)/64 is positive
and integral, and the allowed-row condition is preserved. Consequently
an eventual-coalescence property at S(l-2,a') transfers to S(l,a).
Iteration gives exactly

    (l_h,a_h)=(l_0+2h,64^h*a_0+15*(64^h-1)/63), h>=0.

The offset is integral because the quotient is a finite geometric sum.
Distinct phases of a primitive cycle cannot coalesce under equal-clock
advance, since the map permutes its cycle. This yields the cycle exclusion
without asserting that a replacement predecessor belongs to that cycle.
A base exclusion of two infinite paths transfers as the stronger exclusion,
by the same identity.

This is an implication for coalescing covers. It does not convert every
cycle-only theorem into an infinite-path theorem and does not show that every
high-level signature is a lift of one of these bases.
