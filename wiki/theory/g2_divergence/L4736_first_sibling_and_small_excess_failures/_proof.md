---
name: theory/g2_divergence/L4736_first_sibling_and_small_excess_failures/_proof
title: First-sibling domination and small odd-excess banks fail — argument
desc: Complete small-source maxima certify a second-sibling winner and a unit-source paid entry whose normalized winners all need at least 42 extra odd steps.
tags: []
sources: []
created: 2026-10-29T01:12:52Z
updated: 2026-10-29T01:12:52Z
---

# First-sibling domination and small odd-excess banks fail — argument

***

The computational statements are proved by an exhaustive finite reduction
and the exact checker, at author scope. The source bound and complete
price comparison are those of
[[theory/g2_divergence/L4735_full_price_first_meetings/_index|L4735]].

## Complete finite reduction

For any ancestor of an odd endpoint z, positive forcing gives Q*m<=z.
For Q>1, m<z. An even initial source cannot maximize, since removing its
initial halvings gives a higher price from an odd source. To compute M
on all odd endpoints at most 20000, follow all 10000 positive odd sources
at most 20000 to 1. The checker does so literally, checking termination
within its declared guard; failure to terminate is a failed check. Their
union has 15876 odd states. Removing the contracting 1 cycle leaves a
finite directed acyclic graph, ordered by distance to 1. Initialize price
one at each source and propagate maximal prices along its exact edges.
This computes every stated maximum; an omitted source cannot beat one.
Every tie or larger intermediate state is included in that propagation.

The resulting values are M(2247)=1, M(8989)=1 and
M(3371)=3^34/2^53. The last is attained from 1819 by 34 odd steps and
53 halvings, with literal shortcut word

    11011111111111010011111101110010101011010010110110000.

Its last odd predecessor is 35957, with exponent five, while 2247 has
exponent one to the same odd target. Thus r=2, earlier gain
G=3^33/2^48>16 and full ratio 3^33/2^52>1. In contrast, the original
and first sibling would give only

    max{1,(3/2)M(2247),(3/8)M(8989)}=3/2.

This is a counterexample to first-sibling domination, not to a statement
about all siblings. The same literal word proves the family

    n=2247+2*3^33*t,     m=1819+2^53*t,    t>=0.

Adding 2^53*t preserves its 53 parity bits; both endpoints increase by
3^34*t. This proves the family for all t, with no new source substituted
for an existing original.

## A paid unit source and the complete normalized lists

The first seven odd states from 1567 are

    1567,2351,3527,5291,7937,5953,4465.

The original word is 11111010, with price 729/256. Source 703 reaches
4465 by the literal word

    111111010111111011010111001000111101111101110111001010011101111000011111000.

It has 49 odd steps and 75 halvings, and full ratio 3^43/2^67>1. The
previous odd original state 5953 has price 243/64. The competitor uses
r=1 and sibling 23813 with earlier gain 3^48/2^71>243/16. The complete
maxima above verify M(x_j)=P_j for j=0,...,5, followed by strict increase
at j=6. Its first normalized source is 1055, after discarding the
initial odd step from 703; its ratio is 3^42/2^66.

For completeness of the lists, a paid source at any retained anchor
satisfies m<x_j/P_j. Positive forcing makes x_j/P_j increasing with j,
so the final anchor bounds every earlier one. The last bounds give
m<=1567 and m<=2247 for the two stated original segments. Every positive
odd source in each range is followed to its first retained common state
or to 1; no undecided source remains. Actual full prices yield:

| Original segment | All paid odd sources | Normalized triples (m,h,d) |
| --- | --- | --- |
| 1567, six odd steps | 703,937,1055,1249,1407 | (1055,42,66), (1249,45,71), (1407,43,68) |
| 2247, one odd step | 1819,1915,2047,2155 | (1819,33,52), (1915,38,60), (2047,31,49), (2155,36,57) |

These originals reach 1 later and have no repeated retained endpoint,
so additional laps cannot introduce a missed pre-endpoint meeting.
Thus |h|<=41 misses all normalized winners on the first segment, and
|h|<=30 misses all on the second. No source radius or carry bound enters
this enumeration. These examples do not imply unbounded odd excess on
every infinite original, or supply a merger for a hypothetical minimum.

## Controls

The reduction Q*m<=z uses the positive additive term. It does not apply
to expanding 3x-1 cycles with zero potential. Native 5x+1 prices and
sibling spacing are checked separately by the common evidence; no
ternary formula is used as a quinary exclusion. Every reported source
and parity word is an ordinary positive integer trajectory.
