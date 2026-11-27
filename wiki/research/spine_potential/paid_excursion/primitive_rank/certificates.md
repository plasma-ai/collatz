---
name: research/spine_potential/paid_excursion/primitive_rank/certificates
desc: "Repeated blocks pay their endpoint; specified local valuation and digit rank certificates fail."
tags: []
sources: []
created: 2026-10-28T07:13:00Z
updated: 2026-10-28T11:08:13Z
---

# research/spine_potential/paid_excursion/primitive_rank/certificates

***

The [[research/spine_potential/paid_excursion/primitive_rank/_index|rank route]]
needs an endpoint price for every positive primitive chain. This page states
which proposed certificates fail, which subset can be paid, and what remains
outside those results. All proofs have author standing.

## Bounded and valuation corrections

A potential F(z)>=F(n)+1 on every primitive edge would telescope along
any ancestor chain. A bounded correction to log_q(x+1) cannot achieve
this for q>9/8. The positive family

    n=8^r-5,  W=(110)^r,  z=9^r-5

has r literal primitive edges, while (z+1)/(n+1)<=2(9/8)^r. Its
small relative growth uses a large admitted original. Its endpoint passes
the rank price, so the failure concerns this certificate, not that price.

The [[theory/spine_potential/paid_excursion/L9008_finite_valuation_rank_potential_barrier/_index|finite valuation-bank barrier]]
extends this to

    F(x)=log_q(x+1)+h(x)
         +sum_(a in A) alpha_a v3(x-a)
         -sum_(b in B) beta_b v2(x-b),

where h is bounded, A and B are finite sets of rational integral p-adic
centers, all weights are positive, and no center is a positive integer.
Native CRT tests on 1 and 110 force A to be invariant under both forward
maps and B under both inverse maps. The only candidate finite orbit for
the one-step map is -1, and the 110 map takes it out. The banks must be
empty, reducing to the bounded-correction obstruction.

For the concrete two-center trial

    J(x)=v3(x+1)+(1/2)v3(x+5)-v2(x+1)-(1/3)v2(x+5),

two ordinary positive odd-step families expose both losses. For K divisible
by six,

    n=2*3^K-5 -> z=3^(K+1)-7,     J(z)-J(n)=7/3-K/2,
    n=(2^(K+1)-11)/3 -> z=2^K-5,  J(z)-J(n)=(8-K)/3.

Both shifted height ratios are exactly 3/2. The checker verifies
K=6,12,24,48,96 and the general obstruction's simpler repeated family.
Other signed arrangements, infinitely many centers with a paid norm,
history-dependent charges and inequalities restricted to one original's
actual future are outside the theorem.

The [[theory/spine_potential/paid_excursion/L9013_summable_valuation_rank_barrier/_index|countable-bank extension]]
rules out the displayed signs with a finite logarithmic center-height
moment and a sublogarithmic remainder. Its proof pays the full tail in
the limiting argument. The
[[research/spine_potential/paid_excursion/arithmetic/bank_repairs|geometric and renormalized tests]]
give explicit failures, while leaving other signs, non-atomic banks and
source-dependent charges outside their scope.

## Whole-integer digit potentials

An arbitrary fixed-residue valuation correction also fails, even when it
is unbounded and nonlinear. For any M and any function h, the
[[theory/spine_potential/paid_excursion/L9012_fixed_feature_rank_potential_barrier/_index|fixed-feature barrier]]
rules out F(x)=log_q(x+1)+h(x mod M,v2(x+1),v3(x+1)) for q>9/8.
Take R through positive multiples of 24M. The literal primitive edge
8R-5 -> 9R-5 preserves the residue and both shifted valuations, while
its height ratio tends to 9/8. The h terms cancel exactly. This leaves
growing moduli and ordered histories outside the counterexample.

For base b and window k, let E_(b,k)(y) record the digit length, first
and last k-1 digits, and all overlapping pattern counts of lengths one
through k. The correction h(E) need not be bounded. Nonetheless,
[[theory/spine_potential/paid_excursion/L9009_digit_rank_potential_collisions/_index|exact collisions]]
give primitive edges with equal source and endpoint feature vectors and
(z+1)/(n+1)<8/5:

| Features of x+1 | n | z | Word length | Odd steps |
| --- | ---: | ---: | ---: | ---: |
| E_(2,6) | 1067071 | 1081631 | 19 | 12 |
| E_(2,2) and E_(3,3) | 1664203 | 1872229 | 3 | 2 |
| E_(2,4) and E_(3,1) | 3302235 | 3347291 | 19 | 12 |

Every source and endpoint is checked by exact native iteration, including
all proper-prefix guards. Fourteen retained witnesses cover these and
smaller feature choices. They refute a one-edge charge for the stated
features with **any** h. They do not refute every finite window size, an
ordered digit history, or a nonlocal source-paid inequality.

A different statement, the
[[theory/spine_potential/paid_excursion/L9014_binary_block_rank_rigidity/_index|all-width binary rigidity theorem]],
excludes every fixed-width additive binary reading plus a sublogarithmic
remainder as a global rank charge above base 9/8. It keeps the entire
numeral and all terminal costs. It does not cover arbitrary nonlinear
functions of profile counts or joint full binary/ternary readings.

## Repeated blocks have a terminal payment

Let V be a concatenation of r primitive words with complete affine map
(P n+B)/Q. If an actual positive integer follows V exactly s>=2 times
and ends at z, the [[theory/spine_potential/paid_excursion/L9010_repeated_primitive_terminal_price/_index|terminal divisibility theorem]] proves

    P^s divides (P-Q)z+B > 0,
    z>(5/6)P^(s-1)>=(5/6)3^(r(s-1)),
    (sqrt(3))^(rs)<(6/5)(z+1),
    (8/5)^(rs)<=z+1.

The full carry satisfies B/P<=o/3<=(P-1)/6. The positive integer
in the first line is the payment; it vanishes on the native negative
110 cycle. For three, sqrt(3)>3/2, whereas the corresponding square
base sqrt(5) is below the native-five cap 5/2.

The theorem pays the displayed repeated chain, not all other chains ending
at the same integer. Its first tests check all 41 primitive words of
length at most twelve at repeat counts 1,2,3,4,8,16,32, retaining the
positive original of each (287 checks). They also check every block of
one through four letters over {1,110,111010,111100}, each repeated
two, three or four times (1,020 checks). All carries and divisibility
comparisons are exact; the theorem applies at repeat counts at least two.

## The nonrepetition gap

A repeated suffix U V^s in a chain of N primitive letters pays roughly
3^t, where t=(s-1)|V|. To dominate (3/2)^N by this mechanism alone
requires t/N greater than log_3(3/2). Such a suffix is not forced by
native symbolic coefficient growth. The
[[theory/spine_potential/paid_excursion/L9011_primitive_repetition_avoidance_control/_index|primitive-letter control]]
rewrites the native code of L8998 as pairs PQ and QP, P=110, Q=1.
For first-copy bit length at least 768 it has

    8t<2N+1.

The gap between 1/4 and log_3(3/2) prevents this symbolic repair.
The infinite source is 2-adic and is not asserted to be an ordinary
positive integer. Its retained 4096-bit prefix has 2048 primitive letters,
a least moving positive original of 4094 bits and an endpoint of 4867
bits. Of 2,178 repeated primitive periods, 1,769 meet the bit cutoff;
their largest t/N is 10/221. The endpoint price still passes.

Thus repetition is a useful paid subset, not a complete argument. Arbitrary
ordered compositions retain a concrete first test: for the complete
primitive alphabet of length at most six, enumerate every chain through
seven edges, use its full (P,Q,B), and select its least admitted positive
endpoint. The minima are 2,8,20,80,103,155,175. The open link is a
lower bound uniform over unrestricted primitive words and all depths.
An ordered-carry recurrence for these least representatives is a credible
next attempt; no bounded local correction or repetition assertion is
substituted for it.
