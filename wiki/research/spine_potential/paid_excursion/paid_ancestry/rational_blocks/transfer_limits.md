---
name: research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/transfer_limits
desc: "The symmetric-arc digit alphabet is ternary, and exact two-sided residues do not justify a constant-one density estimate."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T08:00:52Z
---

# research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/transfer_limits

***

## The two normalizations have different words

[[../library/dubickas_2009_powers_small_interval/_index|Dubickas's published Theorems 1 and 3]]
use an interval of width 1/p. Their statement and argument are the
specific examined source, not a claim about the strongest theorem
in the literature. At the symmetric arc of width 2/p from
[[theory/spine_potential/paid_excursion/L11386_native_arc_phase_correspondence/_index|L11386]],
write eta(p/q)^n=a_n+y_n and e_n=1_(y_n<0). Its recurrence gives

    q a_(n+1)-p a_n=e_(n+1)-e_n.                            (3)

Thus the integer-part digit word is Delta e with alphabet
{-1,0,1}. The binary e belongs to the different normalization
v_n=floor(xi(p/q)^n-r/d), whose real error has width 1/d.
Using that binary alphabet with eta's width 2/p combines
incompatible normalizations.

The actual positive original m=31739, v_0=15872 admits

    e=00010,
    v=15872,17856,20088,22599,25424,28602,
    literal word=110110110101110, terminal=57199.

Every native prefix coefficient is at least one. With a zero real
tail for the finite shadow, the first five nearest integers are
1984,2232,2511,2825,3178. Their four digits in (3) are 0,0,1,-1.
This is a live finite counterexample to the alphabet identification,
not an infinite integer realizer. In a hypothetical positive infinite
orbit the tape is aperiodic; it must contain 01,10 and an equal
adjacent pair. Its arc word therefore also has all three symbols.
Passing to an infinite source does not fix the alphabet problem.

Even if one grants a compatible binary normalization at width 2/p,
the proposed balance inequality only becomes

    rho^k+rho <= 2rho^k+2, rho=p/q,

which gives no contradiction. No sufficient complexity bound follows
from this transfer. Arbitrary finite realizability rules out a local
forbidden-factor argument based only on finite admission; it does
not rule out factor restrictions conditional on one infinite ordinary
positive source. Such extra source information remains unproved.

## Overlap does not restore a unique inverse

Put d=p-q, beta=q/p and

    t_s=(d/p)sum_(i>=0)e_(s+i)beta^i in [0,1].

Then t_(s+1)=(p/q)t_s-(d/q)e_s. The two allowed domains
for t_s are [0,q/p] and [d/p,1]. For all three native ratios
their overlap has positive length (2q-p)/p. At t_s=1/2
both successors are strictly inside [0,1]:

| p,q | e=0 successor | e=1 successor |
| --- | --- | --- |
| 9,8 | 9/16 | 7/16 |
| 2187,2048 | 2187/4096 | 1909/4096 |
| 243,128 | 243/256 | 13/256 |

Thus this overlap creates ambiguity, not a unique inverse. Nor
does a fixed blocking repair it. The inverse maps
f_e(t)=beta t+(d/p)e have images covering [0,1]; induction gives
coverage by all 2^k branch intervals at every k. Their total
length with multiplicity is (2q/p)^k. The same union covers
(0,1) with open intervals, so removing endpoint codes does not
create a hole. Exact first tests check k=1 through 7; the
covering identity proves all k.

This refutes the proposed unique-inverse repair, not a stronger
arc exclusion. Every finite binary word also has exact ordinary
admission by
[[theory/spine_potential/paid_excursion/L11391_signed_admission_consumer/_index|L11391]].
Real overlap plus finite admission therefore supplies no local
forbidden factor. Compatibility with one infinite positive
ordinary source remains the missing restriction. The required
phase in L11386 cannot be discarded.

## Exact two-sided ordinary residues

For 8v_(n+1)=9v_n+e_n, iteration gives

    v_n=sum_(i=1..K) 9^(i-1)8^(-i)e_(n-i) modulo 9^K, K<=n,
    v_n=-sum_(j<K) 8^j9^(-j-1)e_(n+j) modulo 8^K.

The inverses are taken modulo the displayed modulus. When the
positive ordinary v_n is smaller than that modulus, it equals
the least nonnegative residue. For a hypothetical infinite source,
v_n is between positive source-dependent multiples of (9/8)^n,
so the least sufficient past window length has size

    K(n)=n log(9/8)/log9+O_(v_0)(1).

This is linear, with positive limiting ratio. It does not give a
fixed-state automaton or a sublinear-memory complexity estimate.

For K=2 the past residue set is {0,9,71,80} modulo 81. It has one
positive member below X=10, whereas 2^K X/9^K=40/81<1. The
member 9 occurs on the actual positive recurrence 7,8,9 with
carries 10. Thus a constant-one density bound is false even for
native finite data. This does not refute every bound with a larger
constant or additive error.

The evidence keeps ten unchanged originals, each with nine or ten
admitted steps, and checks 48 applicable past and 48 future equalities.
It supplies no estimate for their growing-window intersection with
the actual ordinary interval. That arithmetic discrepancy estimate
is the missing step; expected residue density cannot replace it.

## Implication directions

L529 implies no infinite native 9/8 itinerary, which by L11386 is
equivalent to no eventual symmetric arc orbit of half-width 1/9.
This excludes in particular a generalized Z_(9/8)-number, defined
by 0<={xi(9/8)^n}<1/8. More generally, for rho=p/q<2 and
fractional parts f_n in [0,1/q), integer parts g_n satisfy
qg_(n+1)-pg_n=p f_n-q f_(n+1) in (-1,p/q), hence in {0,1}.
After a fixed shift they are positive and meet the native source
transformation. The definition, source and full implication are in
[[research/spine_potential/paid_excursion/paid_ancestry/block_obligations|block obligations]].
No converse from the three block exclusions to L529 is claimed,
nor an implication to or from the classical 3/2 Z-number problem.
For the other ratios, the exact phase condition must be retained
in any use of the symmetric arc theorem. The published full-complexity
conjecture for positive ceiling orbits would exclude all three
restricted languages, with no implication from those exclusions
to the full supplier proved here.
