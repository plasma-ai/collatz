---
name: theory/g0_cycles/shifted_gcd/L2748_coupled_return_exclusion/_proof
title: "Coupled return exclusions at ratio five sevenths"
desc: "Author-recorded argument for L2748."
tags: []
sources: []
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# Coupled return exclusions at ratio five sevenths

***

Author-recorded result, not independently reviewed. This is a partial
cycle-separation result, not the shifted-gcd bound.

Put B=8 and consider ordinary positive integer rows

    2^(1+3k) v = 3u + 5(8^k-1)/7,        k>=0.

For an ordinary integer u, such a next row, if it exists, is unique.
Indeed n=14u-5 is odd and the row is exactly

    (3n+5)/2^e = 14v-5,                e=1+3k.

The right side is odd. Hence e is the exact valuation of 3n+5.
Every row keeps gcd(u,5)=1 if it holds initially. The separation proof
below holds even without this coprimality hypothesis.

## Statement

There do not exist two ordinary positive integers u and 8u-2 whose
respective paths are both infinite in this partial map. Over the
2-adic integers, the only pair with both paths infinite is

    u=67/171,                  8u-2=194/171.

Consequently no positive integer cycle at this ratio has a two-centering
crossing at relative level one. For this level the crossing inequalities

    (5/21)(8-1) < a < (5/14)(8-1)

force the single integer a=2. This argument uses both continuing paths;
it does not assert that a finite same-orbit crossing is impossible.

At relative level two, all possible a=16,...,22 are also excluded from
two infinite paths. This exclusion does not even require the lower
point's path: the higher residue alone is rejected in bounded time.

## Complete finite partitions with no exponent cutoff

The retained partitions cover all ordinary/2-adic integer inputs z. The
shared checker verifies every leaf from the original affine numerator
forms, replays every prefix, and proves disjointness and full coverage. In a cylinder
z=r+2^b t each current physical numerator has the form A t+C, with A,C
ordinary integers. If

    v_2(3C+5) < v_2(A),

the next exponent is exactly v_2(3C+5) throughout that cylinder. An
exponent not congruent to one modulo three rejects the whole cylinder.
A permitted exponent replaces (A,C) by
(3A/2^e,(3C+5)/2^e). An undecided cylinder is split at its next binary
digit. There is no restriction on the possible exponent: a large
valuation is left undecided until another row rejects the cylinder or
more precision resolves it.

The two partitions establish the following implications.

1. If z and 8z-2 both have infinite paths, then z=9 modulo 32.
   The partition has 19 nodes and ten leaves, one the retained cylinder
   and nine rejecting cylinders; the largest precision is seven bits.
   On the retained cylinder the first two words are (4,1) and (1,4).
   They carry the pair to

       v=(9z+15)/32,                  8v-4.

2. If v and 8v-4 both have infinite paths, then v=1833 modulo 2048.
   The partition has 47 nodes and 24 leaves, one the retained cylinder
   and 23 rejecting cylinders; the largest precision is 13 bits.
   On this cylinder the words (4,1,1,1,4) and (1,1,4,4,1) are exact
   permitted rows and return to the same pair relation:

       (v,8v-4) -> (R(v),8R(v)-4),
       R(v)=(243v+1045)/2048.

The checker verifies each rejection's exact valuation, the disjointness
of all leaf cylinders, and that their dyadic measures sum to one. Both
partitions finish: there are no unresolved cylinders and no survivors
outside the retained cylinders. Thus the computational statement is a
finite covering proof, not sampling or a bound on original vertex height.
The asset `pair_return_partitions.json` retains both entire partitions.

For level two, `pair_level_two_partitions.json` has seven separate
one-node partitions. Each of u_high=64z-a, a=16,...,22, reaches a forbidden
valuation using only its fixed residue. No input bit of z is requested.

The separate level-four case u_high=4096z-1440 is excluded by the same
method. `pair_level_four_partition.json` is a complete 53-node
partition with 27 rejecting leaves, at most sixteen input bits, and a
forbidden exponent by the thirteenth row of at least one path. It has
no unresolved input class and no exponent cutoff. The shared checker
verifies every prefix and rejected cylinder from its initial input.

## Infinite-path conclusion

The fixed point of R is alpha=11/19. The retained cylinder in item 2 is
exactly alpha+2^11 Z_2. If both paths continue forever, item 2 applies
after every return. Since

    R(v)-alpha=(243/2048)(v-alpha),

their persistence implies v=alpha modulo 2^(11h) for every h, hence
v=11/19 in Z_2. Item 1 then gives z=67/171. Conversely the displayed
rational pair follows the two initial words and the exact periodic
return forever, so the 2-adic uniqueness assertion is exact.

For ordinary positive integers there is also a direct Archimedean
argument. Every returned v is an integer at least one, whereas
R^h(v) converges to 11/19 with positive contraction factor 243/2048<1.
Eventually it lies strictly between 11/19 and one, a contradiction.
This is where ordinary integrality is used. The rational control is
allowed and is not reclassified as an ordinary integer trajectory.

## Arbitrary finite prefixes

[[theory/g0_cycles/shifted_gcd/L2749_arbitrary_paired_prefixes/_index|L2749 constructs arbitrarily long ordinary paired prefixes at the excluded crossing]]. Thus no uniform finite row cutoff substitutes for the return argument.

## An unbounded reduction in relative level

Let both ordinary positive inputs have infinite permitted paths and

    u_high=8^l u_low-a,
    (5/21)(8^l-1)<a<(5/14)(8^l-1).

If l>=3 and a=15 modulo 64, then u_high=49 modulo 64, so its first
permitted k is at least two. Set

    v=(u_high+15)/64,
    a'=(a-15)/64,                     l'=l-2.

Then v is a positive ordinary integer, and its first k is reduced by
two while reaching exactly the same next point as u_high. This follows
from t_k=9+64 t_(k-2). Thus v has an infinite permitted path and

    v=8^(l-2)u_low-a'.

The lower crossing bound is preserved exactly. The upper bound becomes

    a' < (5/14)(8^(l-2)-1)+15/128.

The first term on the right is a half-integer, and 15/128<1/2.
Since a' is an integer, it is strictly below that half-integer.
Thus the reduced pair is again a strict crossing.

In particular the level-one result excludes all odd-level lifts

    l=1+2h,                a=(47*64^h-5)/21,        h>=0.

This covers an infinite family, not every higher-level crossing.
The other residue classes require a new argument; no finite carry
graph closure is asserted for them.

## Controls and limits

The rational exceptional cycle in u has values
27/19,11/19,8/19,12/19,18/19 and word (4,4,1,1,1).
It is a positive rational common-ratio cycle with some values below one;
it explicitly prevents using the finite graph alone as an ordinary
integer conclusion. The original denominator-13/47 controls and the
q=5 word (1,1,3) retain their actual exponent moduli and ratios and are
not counterexamples to this restricted statement. Neither are the
offset-five/59 clearings, the unit boundary or the sign-changed controls.
The multiplier-five strict cycle remains allowed in its own map.
Here the exact return factor uses 3^5=243<2^11; replacing three by five
would reverse that inequality. No multiplier-independent contraction is
being claimed.

The target G<=2q is still open. Even a global no-crossing theorem would
leave the separate integer height-decoration bridge recorded in the research sketch.
