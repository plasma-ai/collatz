---
name: theory/models_computation/source_elimination/L5498_shadow_phase_switch/_proof
desc: "A native phase-matched prefix, a complete shadow compression and a two-parameter early merger with original exponent lifts."
tags: []
sources: []
created: 2026-10-27T12:50:00Z
updated: 2026-10-27T12:50:00Z
---

# theory/models_computation/source_elimination/L5498_shadow_phase_switch/_proof

***

Author-recorded proof of [[theory/models_computation/source_elimination/L5498_shadow_phase_switch/_index|L5498]].
E and O denote the native shortcut letters x/2 and (3x+1)/2. A
negative rational with odd denominator is used only to certify finite
parity words on a binary cylinder. Every asserted source is an actual
positive integer of the original family.

## Original threshold and the new companion

Use the L5493 progression

    B=5147983394940318+18530201888518410*j,
    A=2B/3+3=3431988929960215+12353467925678940*j,
    Y=3^A,      R=n+1,      j>=0.

L5497 supplies the G(D) entry on its valuation-two exit with q>=3:

    3^(q+2)*(135Y+483)=2^(3q+11)*(10D-1),
    S=D+1,      source clock B+67+3q.

Select directly from the original rank induction

    m=2*3^(A+1)-1,      rho(m)=2^(A+2)<2^B<R.

The inequality follows from A+2<B, which holds throughout the original
progression. This is not a comparison with the current source or an
arbitrary previous companion. After one O, m is 9Y-1. The source is
Y-7 at original clock B+55. In these aligned coordinates every word
below advances both clocks equally, preserving their difference B+54.

Write W=EEOEEOEEO. The source word W(OEE)^q OEO has length
t_G=3q+12 and reaches D+1. The selected companion has the following
native prefix at every long shadow considered below:

| q | Word from 9Y-1 | Value at t_G |
| --- | --- | --- |
| 3 | EOEOOOEOOEEOOOOEEEOEO | 729D-79 |
| 4 | EOEOOOEOOEEOOOOEEEOEEOEE | 243D-25 |
| 5 | EOEOOOEOOEEOOOOEEEOEEOEOEEO | 729D-73 |
| q>=6 | V(OEE)^(q-6)OO | 2187D-217 |

Here V=EOEOOOEOOEEOOOOEEEOEEOEOEEEO has length28. To prove the
unbounded row, retain Z=(27Y+199)/512 and let z_i be its i-th
OEE return. The word V reaches

    X(z_6)=(2187z_6-437)/2.

This is a finite affine calculation; its native guard follows from
v2(135Y+483)>=29 when q>=6. If z'= (3z+1)/8 is a subsequent
odd-source return, then

    T_OEE(X(z))=X(z').

Its letters are native: a return has z=13 mod16, giving X(z)=5 mod8.
At the valuation-two exit z=1 mod8, X(z)=3 mod4, so OO gives
2187D-217. The three shorter rows follow by composing their displayed
words. Their native guards can be checked at the rational parameter
corresponding to D=-6; the actual long-shadow guard agrees with it to
more bits than the word length.

## A complete compression at all sufficiently long shadows

Set k=v2(D+6), write k=3r+s with 0<=s<3, and put
M=(D+6)/2^k, a positive odd integer. This is a parameter of the same
original, not a new source. The source follows (OOE)^r and reaches

    S=3^(2r)*2^s*M-5.                         (1)

The selected companion has a finite approach to the same negative
three-cycle. The exact approach words, from the preceding table, are:

| q | r0 | Companion word of length 3r0 | Negative endpoint |
| --- | --- | --- | --- |
| 3 | 11 | OOEOOOOEOOEOOEOEEEEEEEEEOEOEEOOEE | -7 |
| 4 | 5 | OEEEEOEEEEOOEEO | -10 |
| 5 | 14 | OEOEOOEOOEEEOEOOOOEOEEEOOOEOOOEOOEEEEEEEEO | -10 |
| q>=6 | 14 | OEEEOOEOOEEEOEOOOOEOEEEOOOEOOOEOOEEEEEEEEO | -10 |

Compose each word as (3^o*x+c)/2^(3r0). Its coefficient, together
with that in the preceding table, is 3^(2r0-1)/2^(3r0), except at
q=4 where it is 3^(2r0)/2^(3r0). Evaluating at D=-6 gives the last
column. These two calculations determine the complete affine map.
Every letter is native at that negative integer input. Because the
actual parameter differs from -6 by 2^k M, k>=3r0, the same finite
words are native at the actual positive integers. No infinite shadow
or negative original is inferred.

For r>=r0, follow the approach by (OEO)^(r-r0) at q=3 and by
(EOO)^(r-r0) at q>=4. These are the respective native cycles at
-7 and -10. Their positive variable term is divisible by8 before
every full block. Thus the actual companion endpoint is exactly

| q | Companion P | Relation with (1) |
| --- | --- | --- |
| 3 | 3^(2r-1)*2^s*M-7 | S=3P+16 |
| 4 | 3^(2r)*2^s*M-10 | S=P+5 |
| q>=5 | 3^(2r-1)*2^s*M-10 | S=3P+25 |

The source clock here is B+67+3q+3r and the companion clock is
13+3q+3r. The old companions may be retained, but are not needed
for these identities. The new companion label is always the same m.

All three possible remaining binary valuations have complete immediate
exits. The new source/companion relation is S'=3^a P'+b:

| q | s | Source word | Companion word | (a,b) |
| --- | --- | --- | --- | --- |
| 3 | 0 | E | E | (1,8) |
| 3 | 1 | OE | OO | (0,11) |
| 3 | 2 | OOO | OEE | (3,53) |
| 4 | 0 | E | O | (-1,7/3) |
| 4 | 1 | OE | EE | (1,4) |
| 4 | 2 | OOO | EOE | (2,17) |
| q>=5 | 0 | E | O | (0,12) |
| q>=5 | 1 | OE | EE | (2,19) |
| q>=5 | 2 | OOO | EOE | (3,80) |

Substitute the corresponding odd M into (1) and P to verify every
letter and relation. The fractional relation at q=4 is an equality
of the actual positive integers, equivalently 3S'=P'+7. It does
not authorize dropping their ternary guard. The clocks advance by
s+1 in each row. This compresses all k in its stated range into
nine bounded relations, not a closed selector for their successors.

One successor already admits recursive integer progress. On the
q>=5, s=0 exit S=P+12, the guard P=95 mod256 supports the words

    source: OOEOEOOE,       companion: OOOOOEEE,
    P'=(243P+211)/256,      S'=P'+12.

These are native on the entire guard and P'<P for every positive
P in it, since P>=95>211/13. The exact identity

    13P'-211=(243/256)*(13P-211)

makes the maximal consecutive repeat count floor(v2(13P-211)/8).
It is finite for a fixed positive integer P, which cannot equal211/13.
This guard is compatible with actual entries: at the preceding shadow
endpoint it is U=73 mod512, and binary exponent lifting supplies
originals for every fixed q>=5 and r>=14. The return does not cover
its complement or supply a common rank for all nine modes.

## An unbounded terminal after the q=3 shadow

Take q=3, r>=11 and s=0. Set U=3^(2r-1)M, so the pair is

    (S,P)=(3U-5,U-7).

On U=1 mod16, words EOOO and EOEE reach

    S_0=(81U-97)/16,    P_0=(3U-19)/16,
    S_0=27P_0+26.

For h=v2(P_0+1)>=0, write P_0+1=2^h w. Simultaneous O letters
preserve S=27P+26. After exactly h such letters the companion is
P_h=3^h w-1, an even positive integer. If

    P_h=146 mod512,

the source word EEEEEEEO and companion word EOEOOOEE merge at

    (81P_h+206)/256,

an odd integer. The words have eight letters and their constants and
coefficients agree. The native guard is already P_h=146 mod256;
the extra bit makes the endpoint odd.

Equivalently the entire guard is

    U=1+2^(h+4)*w0,
    w0=49*3^(-h) mod512.                         (2)

This enforces v2(U-1)=h+4 and hence the actual h above. For every
r>=11,h>=0 it defines one odd M class modulo2^(h+13), by multiplying
(2) by3^(1-2r). It is not an independent choice of M after fixing
the original. All source and companion words from Y-7 and9Y-1 have
the same length

    L=3r+h+33.

The actual clocks at the merger are therefore B+3r+h+88 from n and
3r+h+34 from m. In particular the merger is literal and unequal-time
from the original integers. The long shadow and the long joint odd run
are both compressed by their actual valuation parameters.

## Actual originals and early rank

For q=3 the exact entry equation simplifies to

    D+6=(3^(A+8)+12816101)/2^21,
    M=(3^(A+8)+12816101)/2^(3r+21).

Together with (2) this defines one Y=3^A class modulo2^(L+1).
It lies in Y=11 mod16, and its exponent lift has A=187 mod256.
It also gives v2(135Y+483)=20 exactly, hence the actual maximal
return count is q=3. These are guards on the original, not merely
on a free post-shadow M.

For completeness, for N>=3 the order of3 modulo2^N is2^(N-2).
The assertion follows from v2(3^(2^e)-1)=e+2 for e>=1, proved by
factoring the difference of successive squares. Thus every such Y
residue has a unique A class in A=3 mod4 modulo2^(L-1). The original
progression has step of exact two-adic valuation2, so each class has
infinitely many actual nonnegative j lifts. Three exact congruences
are retained in the evidence, with their construction replayed.

Retain the sufficient height condition B>=72*(L+1). There are only
finitely many smaller B per fixed r,h; they are not discarded. The
literal identities hold without this extra condition. To establish
the early-rank assertion, use the L5496 prefix estimate: at a prefix
of length t from Y-7 the value is (3^o Y+c)/2^t. At its odd
checkpoints c+2^t is nonzero; after W, c is positive and stays so.
The bound |c+2^t|<=8*3^t gives v3(c+2^t)<=t+1. The height guard
ensures A>t+1 and gives

    rho(prefix)>=Y/6^(L+1)>R.

Here Y/R>2^(B/18), the original bound of L5496. Every even prefix
shares its rank with a later odd prefix, which exists within the
word because the meeting is odd. L5493 supplies nonpayment before
Y-7. Thus the whole guarded merger precedes original-rank payment.

## Mass, controls and scope

Every branch retains its original atom 4/R^2. The changed companion
is chosen under rho(m)<R; neither the local parameter nor a negative
point supplies a new atom. Reassignment is not absorption. Signed
terminal flux is counted only at literal absorption, as in L5250.

The native 3x-1 cycles through5 and17 and5x+1 cycles through13 and17
retain their full positive mass. At the original n=3 mod4 packet entry,
both controls have an even first image; the required plus-three OO
entry is absent. The word identities above must also use the actual
plus-three O and its literal parity guards. Negative cycles are finite
word templates, never positive control absorption certificates.

The theorem gives neither payment nor merger on every complementary
exit of the table. Short shadows, other negative centers and general
terminal companions remain outside this construction. In particular
no binary-cylinder estimate is an original-source tail bound, and
global fixed-original exhaustion remains open.
