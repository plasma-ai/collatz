---
name: research/models_computation/base_six_costs/comparison_repairs
title: "Counter resets and lexicographic comparison limits"
desc: "Literal reset families refute clipped run counters; lexicographic reset payment and its exact verifier remain open."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Counter resets and lexicographic comparison limits

The [natural-tuple construction](argument.md) requires a cost on the units
that decreases weakly on every shortcut edge and strictly on odd edges.
The following tests concern two proposed repairs of the
[[theory/models_computation/L9491_mixed_radix_additive_obstruction/_index|additive obstruction]].
They do not exclude arbitrary counter programs or lexicographic tuples.
Their standing is author-recorded; the [evidence entry point](evidence/_index.md)
replays the literal counter examples with exact rational arithmetic.

## Clipping an initial one-run does not pay its reset

Write o(n) for the odd part of n, L(n) for its binary length, and v2 for
the 2-adic valuation of a positive integer. Consider

    h(n)=c*L(n)+a*max(0,v2(o(n)+1)-theta*L(o(n))),
    a>0, c>=0, 0<=theta<1.

For R=6k+5, k>=0, let

    x=(2^(R+2)-5)/3,       z=2^R-1.

These are positive ordinary units, and the actual path is x to 2z to z.
Here v2(x+1)=1, L(x)=R+1, and v2(z+1)=L(z)=R. Thus

    h(x)-h(z) <= c+a-a*(1-theta)*R.

For large R this is negative, contradicting even weak payment along the
two actual edges. With a=2, c=1 and theta=1/2, the path 41 to 62 to 31
has total difference -4, and its first edge has difference -5. For
theta>=1 the clipped term vanishes because v2(o+1)<=L(o). The remaining
length cost cannot pay 7 to 11, even when c=0 and strictness is required.

Adding a second clipped valuation at the backward centre -5/3 gives

    h(n)=c*L(n)+a0*max(0,v2(o(n)+1)-theta*L(o(n)))
                    +a1*max(0,v2(3*o(n)+5)-theta*L(o(n))).

The tested repair also fails. For R>=2, choose a positive odd y satisfying

    16*2^R*y = 41 mod 27,
    x=(16*2^R*y-23)/9,    z=2^R*y-1.

The congruence makes x an ordinary unit congruent to 2 modulo 3.
The four actual parities are odd, even, odd, even, ending at z.
At the source the two valuations are 1 and 3; at the target the first
valuation is R. The specific choice R=16, y=17 gives

    1980641 -> 2970962 -> 1485481 -> 2228222 -> 1114111.

For a0=a1=1, c=0, theta=1/4 the total cost difference is -43/4.
The same path refutes all 24 retained choices
a0 in {1,3}, a1 in {1,7}, c in {0,5}, and
theta in {1/4,1/2,3/4}. The entry point also retains 36 parameter choices
for the first counter. These tests show why adding the single missing
centre is insufficient; they are not a theorem excluding every possible
collection of counters or output operation.

A verifier for one counter on each numeral has a further unresolved
interface: the source/target product normally has two counters. A
one-counter decision procedure cannot be applied without proving a
reduction for that actual guarded product. No such reduction is held.

## Additive tuple coordinates need a separate argument

Zero stationary mean alone does not imply bounded cost. A base-six reader
can count initial digits 5 and move permanently to a zero-cost sink on
the first other digit. Its uniform average cost per digit tends to zero,
yet its value on the word 5^r is r. This particular reader is not a weak
unit rank: its values on 10 and 5 are zero and one, respectively.

There is a stronger boundedness argument when weak payment on every unit
edge is assumed. L9491's literal cylinder steering forces a common closed
component mean. Its correlated odd-chain averages, with required drop
zero, force that nonnegative mean to vanish. All transitions in any such
closed component then have weight zero. A fixed unit prefix reaching it
therefore has uniformly bounded cost on every canonical extension.

To transport that bound, follow the prefix's fixed b-step shortcut block.
Its image has form z+3^e*t, e>=1, with z a unit. For any target unit n,
choose k from finitely many values with 2^k*n=z modulo 3^e; the powers of
2 exhaust the units modulo 3^e. Increasing all these choices by a common
period makes t=(2^k*n-z)/3^e positive and all preliminary steps nonhalting.
The same source cylinder then reaches n after that block and k halvings.
Weak payment bounds the leading cost on every unit. This is an
author-recorded observation using the same literal steering argument,
not a completed obstruction to tuples.

The missing implication is payment by lower coordinates when the leading
coordinate is unchanged. A lower coordinate may increase without bound
when the leading one drops. Boundedness of the leading coordinate gives
no bound on those resets and no scalar payment on its invariant levels.
Thus no lexicographic-to-scalar reduction is established.

An exact verifier must also allow higher-coordinate payment to mask a
lower-coordinate loss. A path with prefix cost (1,0), repeated loop cost
(0,-1), and terminal cost zero has total (1,-k), lexicographically positive
for every k>=0. Its productive loop is lexicographically negative.
Consequently the absence of productive negative cycles, although necessary
in the scalar setting, is not a necessary lexicographic acceptance test.
This is a counterexample to that proposed verifier rule, not an orbit or
a rank construction.

The [matrix and correlated-cone construction](registers.md) specifies a
finite sufficient certificate without assuming a counter-product decision
procedure or a lexicographic negative-cycle criterion. Its universal odd
payment remains open. Native 3n-1 and 5n+1 cycles still telescope to zero
total scalar difference and defeat any positive total odd margin; the
partial comparisons above do not evade those controls.
