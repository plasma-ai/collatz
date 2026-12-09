---
name: theory/g2_divergence/L4875_closed_return_controls/_proof
title: "A long-burst closed excursion and an arbitrary-delay family"
desc: "Exact paired words, ordinary cylinder lifts, whole-prefix prices and complete future checks."
tags: []
sources: []
created: 2026-10-27T21:15:00Z
updated: 2026-12-09T08:21:53Z
---

# A long-burst closed excursion and an arbitrary-delay family

***

The statement is [[theory/g2_divergence/L4875_closed_return_controls/_index|L4875]].
Write p=3^max(a,0), q=3^max(-a,0), b=qX-pY. Given an output
parity e, the exact input parity and next carry state are

    f=(b+e) mod 2, a'=a+f-e,
    k=f+min(a,0)-min(a',0),
    b'=(3^k b+q'f-p'e)/2.                         (1)

For a binary word w of length L and weight s define its nonnegative
affine carry C(w) by T_w(x)=(3^s x+C(w))/2^L. Reading a bit e
at position j updates C to 3^e C+e*2^j. The residue
-C(w)3^(-s) modulo 2^L is the unique ordinary residue realizing w.
This follows inductively from the parity congruence at every prefix. (This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)

## Complete ordinary closed excursion

Start at (a,b)=(0,-1), so X=Y-1. Output 00 forces input 11,
giving a=2 and X=9Y-1. Next output 1^59 forces input (011)^19 01,
ending at a=-18 and X=3^-18 Y+beta, beta=3^-18-7.
The first integer clearing word of beta is

    K=01011011101101110111100111,

of length 26 and weight 18, with T_K(beta)=-3. Its rational
branches are determined by numerator parity, the denominator being odd.
Every proper prefix remains nonintegral. Supplying 26 output zeros
then gives (a,b)=(0,-3); output 100 forces input 010 and returns
to (0,-1). Thus the complete words are

    U=11 (011)^19 01 K 010,
    V=00 1^59 0^26 100.                           (2)

They both have length 90 and weight 60. Direct application of (1)
gives C(U)-C(V)=3^60-2^90. Their multiplier is (9/8)^30>1.
Every input prefix has homogeneous multiplier at least one. The
maximum input run is four, while the output run is 59.

Prepend the input guard P=1^10 011000. Its paired output prefix
is 1^9 001101; (1) takes the initial (1,2) to (0,-1) at output
clock 15. The least positive ordinary residue for PU is

    n=19890039471474850251003110276095,
    h=9945019735737425125501555138047.

The input word has length 106. Replaying both originals gives the
stated paired words and endpoints, and every input value through
clock 106 is at least this same n. The last input value is
5523144992808465576183590665185112.

The complete triple (X,Y,a) repeats after a transient of 630 pair
clocks with period two. The retained checker discovers and verifies
that repetition directly; no termination bound for arbitrary sources
is assumed. The exact complete envelopes at the initial unit cut are

    D_n(16)=6,   D_h(15)=173.                     (3)

To compute a complete supremum from a certified eventually periodic
tail, retain the transient and one full period beyond the cut. Any
later copy of a phase has the same depth and a strictly larger time
penalty, so it cannot increase the maximum. Formula (3) is therefore
not a truncated-envelope assertion. The output score 173 is already
3*59-2*2 from (2).

This convergent example refutes the stated local charge; it does not
refute a source-dependent bound or any claim restricted to a divergent
least bad original. Completing a return does not by itself erase the
deep output burst produced by the negative rational shadow.

## Delay without deep output runs

The following words are exact transitions of (1):

| Role | Input | Output | State transition |
| --- | --- | --- | --- |
| Entry | 00000001111111110 | 10101011010001001 | (0,-1) to (1,16) |
| Repeat | 110 | 101 | (1,16) to (1,16) |
| Exit | 00001000 | 00000011 | (1,16) to (0,-1) |

Insert k>=0 repeats. The length is 25+3k, the common weight is
10+2k, and the multiplier is (3^10/2^25)(9/8)^k. The entry's
lag-zero visits are 0,13,14; the exit's, measured from its own
start, consist only of clock eight. The repeat visits lag one, one, two and one,
so it never visits zero. These lists give the largest raw lag-zero
gap 3k+11 for k>=1. Direct enumeration of entry, one repeat and
exit gives 25 distinct (a,b) states and lag range [-4,2]. Repetition
introduces no additional states.

Each input block has longest odd run nine and each output block has
longest odd run two. Between consecutive output blocks, the terminal
11 meets the next initial 1 then zero, so runs have length at most
three in every concatenation. The complete formal output envelope is
therefore at most nine. Taking repeat counts k_j sufficiently fast
that the long zero-lag gaps dominate twice their starting clocks makes
the selected lag-zero gap envelope infinite from every cut. The depth
bound remains nine. Lag one has bounded gaps in this same language.

For a finite ordinary realization with the displayed floor, prepend
the input guard 1^21 011000. It puts the actual half-source pair at
(0,-1). The guard multiplier is 3^23/2^27. The entry's minimum
prefix multiplier is 1/128, the repeat never drops below its starting
multiplier, and the exit's minimum is 3/256. The complete excursion's
minimum is at least 3^10/2^25. Thus the full input minimum homogeneous
multiplier is at least min(1,3^33/2^52)=1. All carries are positive,
so every ordinary member of the full input cylinder pays its original
floor. Its companion word is forced by (1); it is not chosen freely.

The guard is paid separately for each finite excursion. No infinite
ordinary realization of arbitrarily prescribed repeat counts follows.
The all-k identities follow from the three fixed transitions, not
from extrapolating finite experiments. These formal controls apply
to timing in a proposed ternary proof; they make no convergence claim
for either native control map.
