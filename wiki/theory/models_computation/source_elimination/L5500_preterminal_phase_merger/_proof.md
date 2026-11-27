---
name: theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_proof
desc: "Native earlier-phase words, a uniform original-rank contraction, and inclusion of every giant terminal-family original."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:00:00Z
---

# theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_proof

***

This is the author-recorded proof of
[[theory/models_computation/source_elimination/L5500_preterminal_phase_merger/_index|the earlier-phase merger]].
Write T(x)=x/2 for even x and T(x)=(3x+1)/2 for odd x. E and O
always assert these native parities. For positive x with odd part y,
write y+1=2^h 3^s v, gcd(v,6)=1, and set rho(x)=2^(h+s)v.

## The exact original guard

The congruence 3^32 K+117065=0 modulo 2^22 has the unique solution
K=2902327 modulo 2^22. Combining it with K=2 modulo 3 gives exactly

    K=7096631+12582912*j,       j>=0.

Hence X=(3^32 K+117065)/2^19 is an integer divisible by eight.
It is positive, and n=2^36 K-5 is a positive odd multiple of three.
Thus rho(n)=n+1=R. The original is fixed throughout the construction.

Let W=(OOE)^12 EOEO O^6 EOEOEOEEO, of length 55. It is native on
this whole guard and sends n to 81X-19. Here is a finite verification
and its universal extension. At the least K the exact values are

    K0=7096631,               X0=25082016975082072,
    n0=487676768908476411.

Applying the displayed word gives 81X0-19 with every asserted parity;
the executable evidence checks each letter. A change K->K+12582912
changes n by 3*2^58. Two integers congruent modulo 2^t have the same
first t native letters: after each shared letter their difference is
still divisible by the remaining power of two. Consequently W is
native for every j. Its affine formula follows by composition, or from
the intermediate identity

    T^40(n)=(3^26 K-31)/16.

All coefficients in the source's word are positive. The base positive
path therefore remains positive at every larger K. No infinite path
is used to establish this finite guard.

## The changed companion

For every positive X divisible by eight the words below are native:

    81X-19 --O--> 243X/2-28 --E--> 243X/4-14
           --E--> 243X/8-7,

    16X-5 --O--> 24X-7 --O--> 36X-10 --E--> 18X-5
           --O--> 27X-7 --O--> 81X/2-10 --E--> 81X/4-5
           --O--> 243X/8-7.

Every value is a positive integer. In particular the source and the
new original companion m=16X-5 meet at actual clocks 58 and 7.
There is no clock reset, negative original, or formal inverse orbit.

The companion has smaller canonical rank, even though a comparison
with the current source would not suffice. Indeed

    4X-1=(3^32 K-14007)/2^17,       14007=3*4669,

so v3(4X-1)=1. Because m+1=4(4X-1), this gives

    rho(m)=(32X-8)/3.

The inequality 5 rho(m)<3R is equivalent to

    (9*2^55-160*3^32)K > 160*117065-4*2^19.

The two constants are 27775942954381152 and 16633248, respectively.
Thus the inequality holds for every positive K; there is no discarded
small-parameter exception. This proves rho(m)<3R/5<R.

One way to find the words is to compare their negative constant terms:
the source offset -19 reaches -7 by OEE, whereas the offset -5 reaches
-7 by OOEOOEO. Matching their variable coefficients gives 16X-5.
These offsets explain the construction; the positive paths and original
rank inequality above prove it.

## The complete terminal family

[[theory/models_computation/source_elimination/L5493_terminal_companion_switch/_index|L5493 defines positive originals with]]

    B=5147983394940318+18530201888518410*i,       i>=0,
    X=2^B,       K=(2^(B+19)-117065)/3^32,
    n=2^36 K-5,       R=n+1.

That result gives integral K=2 modulo 3. Since B>=3, its defining
equation also gives K=2902327 modulo 2^22. Thus every such original
belongs to the progression just proved, with no further exponent guard.
The new companion is 16*2^B-5 and the meeting is 243*2^(B-3)-7.

L5493 proves that no forward source rank falls below R through clock
B+55. In particular no such decrease has occurred by clock 58.
The new literal merger therefore closes every member of that family
before ordinary rank payment. The original's later state 3^A-7,
A=2B/3+3, may still have the complicated successor guards recorded in
L5494-L5499. Their closure is unnecessary for these original labels.

## Induction, mass and controls

Under H(R), every positive integer of rank below R terminates. Since
rho(m)<R, the actual m terminates; the literal meeting proves the
termination of n. This implication has no premise about the future
source orbit, the termination of an auxiliary center, or an exponent
selector. It does not establish H(R) for every original.

For the literal T pushforward L_T, put

    h=sum_(t=0)^57 delta_(T^t(n)) - sum_(u=0)^6 delta_(T^u(m)).

Then (I-L_T)h=delta_n-delta_m, because the two endpoints agree.
Multiplying by the unchanged original atom gives its exact signed
source reassignment. Its finite occupation cost is at most 65 times
that atom. No mass is removed at a companion choice; terminal flux
is charged only at an actual absorber. The same literal merger has
the quotient interpretation used by the source-elimination consumer.

The original n is 3 modulo 4, so its initial OO is native only for
the plus-three map among the stated controls. Under both 3x-1 and
5x+1 its first native image is even, contradicting that second O.
Thus the rule does not absorb the complete 3x-1 cycles through 5
and 17 or the 5x+1 cycles through 13 and 17. The evidence retains
their positive cycle mass. The proof uses the same original positive
integer, not a compatible infinite adic branch or binary partition weight.
