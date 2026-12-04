---
name: research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/winding_search
title: "Complete winding ranges and exact scale repairs"
desc: "A primitive doubled-period native witness escapes every one-period dyadic trial; complete 6-smooth scale bounds identify an arithmetic repair that still fails the first bad placement."
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T15:45:00Z
---

# Complete winding ranges and exact scale repairs

## Direct centered windings

[[theory/models_computation/L9598_finite_centered_winding_search/_index|L9598]]
gives a finite complete decision procedure for every direct dyadic
centered partner of every repeated display of a supplied unit source.
At each actual source label X, integrality bounds a contracting
scale 2^(-m) by m<=v2(X-1); the high boundary bounds an expanding
scale by 2^m(X-1)<M-1. No exponent cutoff is guessed.

A successful native trajectory must return to its initial Y while
remaining below M. If its least period and odd count are q,l, then
lp=kq gives the matching density. Taking L=lcm(p,q) pays the whole
larger modulus D_L=2^L-3^(kL/p), via

    S(v)=aS(w^(L/p))+(1-a)D_L.

The procedure tests at most M-1 distinct labels per trial and can use
L/p<=M-1. It still does not force any initial phase to be periodic,
stay below M, or have the required density. A nonempty tail is rejected
in this direct family; eventual-state schemes are a broader question.

## A primitive doubled-period witness

At native offset 45853, use

    w=0110011111101000,
    v=11010000111100011111011011010010.

The full certificate is

    source: Q=65536, A=19683, D=45853, S=89806,
    R=Q+A=85219,
    target divisor=R D=3907546807,
    target numerator=R(2S-D)=11398808221,
    starts: 89806 -> 133759,
    maxima: 927362 -> 839090.

All source and target labels are respectively distinct, proving least
periods 16 and 32. The target's first and second halves have eight
and ten ones, while each source traversal has nine. The intermediate
centered state is 2/3 rather than 2; both type and state close after
the second traversal.

Every one-period dyadic centered trial at every cut is excluded from
strict descent by a complete range check: 49 admissible trials,
largest exponent 5. The condition at general native offset is
0<s+2^m(X-s)<M for expansion and m<=v2(X-s) for contraction.
The exact numerator at each cut is decoded at the source's full type,
and every decoded cycle's complete maximum is compared. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/evidence/_index|retained evidence]]
reconstructs this entire domain and both complete phase lists.

This example proves that one traversal is an unjustified restriction.
It does not supply a unit source. If a unit source satisfied the same
formal identities, literal S=DX would give
S(v)=D_2(2X-1), paying the entire D_2; dividing this offset example
does not establish that premise.

## All positive 6-smooth scales at one ordinary source

Consider a=2^i 3^j with i,j arbitrary integers, and Y=s+a(X-s).
Write

    X-s=sign*c*2^u*3^v, gcd(c,6)=1.

Exactly the integral trials are

    Y=s+sign*c*2^e*3^f, e,f>=0,
    a=2^(e-u)*3^(f-v).

For the nonzero differences considered here, and M>s, the complete
strict bound is c2^e3^f<M-s for positive sign, or c2^e3^f<s for
negative sign. This is a finite range derived from actual valuations
and the high boundary. The zero-difference case Y=s is separately
terminal and cannot give a nonterminal unit output.

For each trial decode the entire proposed same-type numerator

    S(v)=aS(rotation(w))+(1-a)D.

The denominator of a has only primes 2 and 3, both coprime to the
source's D. Thus a literal integral numerator partner transmits
full ordinary source integrality. Native parity and every actual
phase still have to pass; native targets at a single cut are not
automatically closed same-type words.

The complete tests are:

| Native source | Admissible cut/scale choices, including identity | One-period descending choices |
| --- | ---: | ---: |
| 11100 at offset 5 | 21 | 0 |
| UUH^6 at its primitive offset | 1244 | 55 |
| UH^2UH^4 at its primitive offset | 847 | 0 |

U,H are the source blocks of L9597. The 55 choices are counted at
their cuts and scales; they are not asserted to be distinct cycles.
The positive row recovers the certified grammar. The last row is
the exact placement counterexample from
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/centered_states/grammar_limits|the phase-cost analysis]].
The arithmetic scale repair therefore fails on that source even
after exhausting every positive 6-smooth one-period scale.

Following each trial below M for up to six source traversals also
finds no direct same-density winding in either zero row. This
extension is explicitly bounded. It is not an all-r exclusion; the
one-period exhaustion and the all-r finite unit-source decision
theorem have different scopes.

## The original insertion calibration and controls

For w=11100 at offset235, Q=32,A=27,D=5,S(w)=19 and X=893.
The complete source equation is 235S=4465=DX. Appending (10)^r
has divisor D_r=32*4^r-27*3^r, and native nonterminal integrality
requires D_r to divide D(X-235)=3290. The divisor increases strictly;
its first four values are 47,269,1319,6005. Hence the complete
admissible range is r=1,2,3 and only r=1 succeeds. Its target is

    445,785,1295,2060,1030,515,890,

with numerator 89 and maximum 2060 below source maximum 3572.
For every positive odd u, offset235u and labels multiplied by u
give the same r=1 certificate, since 47 divides 3290u. Its complete
range is the finite set D_r<=3290u. The specialization u=1/235
is not a native integral scaling and supplies no unit transfer.

The four native control exclusions retain their first-divisor bounds:
3x-1 at minima 5 and 17 gives 11>4 and 2465>2224; 5x+1 at minima
13 and 17 gives 971>36 and 971>48. For the negative controls,
|D_r|=3^r A-2^r Q increases because A>Q and 3>2. For the positive
5x+1 controls, D_r=32^r Q-25^r A increases because Q>A and 32>25.
Thus these exclusions cover all r, independently of any finite
auxiliary checks. The terminal insertion reproduces {1,2}; rational
19/5 and 5/7 lack ordinary unit-source integrality. Nothing in the
centered compiler changes those conclusions.
