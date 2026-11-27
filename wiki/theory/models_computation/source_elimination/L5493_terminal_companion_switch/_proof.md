---
name: theory/models_computation/source_elimination/L5493_terminal_companion_switch/_proof
desc: "Compressed integral sources, exact negative-offset cycling, original-rank inequalities, and a seven/eight-step merger after a terminating companion."
tags: []
sources: []
created: 2026-10-27T07:00:00Z
updated: 2026-10-27T07:00:00Z
---

# theory/models_computation/source_elimination/L5493_terminal_companion_switch/_proof

***

This proves the [terminal-companion switch](_index.md) at author standing.
For a positive integer x, remove its even factors to get odd y, write
y+1=2^h 3^s v with gcd(v,6)=1, and set rho(x)=2^(h+s)v.
The map is T(x)=x/2 on even x and T(x)=(3x+1)/2 on odd x.

## Integral originals

Set

    B0=5147983394940318,   D=18530201888518410=10*3^32,
    B=B0+D*j,            A=2B/3+3,       X=2^B,
    K=(2^19*X-117065)/3^32,
    n=2^36*K-5,          p=(2^14*X-4729)/729.

The two modular equalities

    2^(B0+19)=117065+2*3^32 mod3^33,
    B0=8 mod10

are checked by repeated squaring. They can also be reproduced by lifting
the exponent one ternary digit at a time, choosing the unique lift of
2^e=117065 modulo3^r through r=32, then the lift of
2^e=117065+2*3^32 modulo3^33. The exponent at the last stage is
1441943017236655 modulo2*3^32. Adding that modulus once and subtracting
nineteen gives B0.

The period D is a multiple of the orders of two modulo3^33 and modulo11.
Consequently K is an integer with K=2 mod3 and K=9 mod11. Also K=23
mod32, since 3^32=1 mod32 and 117065=9 mod32. Thus K=119 mod1056.
Every B is a positive multiple of six, greater than72. Define

    v=(2^9*X-125)/729,       q=3^5*v=(2^9*X-125)/3.

Then v is positive odd, 3^26*K-15=2^10*v, and v3(v)=1.
Furthermore q-1=128*(4X-1)/3 has valuation exactly seven at two.
The formulas give p=32v-1, and all stated quantities are positive
integers. In particular n is divisible by three and rho(n)=n+1=R.

The exact rank of p is

    rho(p)=(2/3)*(p+1)=(2^15*X-8000)/2187<R.

The last inequality follows either by substituting K or by
rho(p)=(3^25*K-5)/16 and 3^25<2^40, with the positive constant
margin retained for K>=1.

## Literal source and companion words

The source follows (OOE)^12 EOEO to
z=(3^26*K-31)/16=64v-1 at clock40. The next six odd letters
give S0=3q-1 at clock46. The companion follows O^5 to P0=q-1
at clock5. These parities follow from K=23 mod32 and the exact
height of v; they do not use a conjecture about a shadow orbit.

The source's next nine letters are EOEOEOEEO. Direct substitution gives

    T^55(n)=81X-19,       T^14(p)=X.

The whole companion word to one is O^5 E^7 O E^(B+1).
Its length is B+14, and every earlier value exceeds one. Thus this
is its first hitting time, not merely a later visit to the terminal cycle.

For the next B simultaneous letters, the companion only divides by two.
The source follows the negative offsets

    -19, -28, -14, -7, -10, -5, -7, ... .

Its actual word is OEE (OEO)^(B/3-1). This is a finite positive-source
identity: an affine coefficient times a remaining power of two is
added to each offset. The remaining power fixes every parity up to
the stated endpoint. After OEE the state is243X/8-7, and an OEO
block sends y+7 to9(y+7)/8. Therefore

    T^(B+55)(n)=3^A-7,       T^(B+14)(p)=1.

## No earlier source rank payment

Let c=2^55/3^32. Then R=cX-117065*2^36/3^32-4<cX-4.
The exact inequality c<81/4 will be used below.

For the first eleven complete OOE blocks the odd endpoints are
9^i*2^(36-3i)*K-5. Their ranks are these endpoints plus one,
and increase. Ranks within each block agree with an adjacent endpoint
until the final even normalization. At the twelfth endpoint that
normalization gives rank3^23*K-1>R. The following OEO segment and
the interior of the six-letter odd run have rank
(3^25*K-5)/8>R. The coefficient comparisons are
3^23>2^36 and 3^25>2^39; their constants also have the required sign.

From clock46 through55, the possible ranks are

    256X-62, 192X-46, 144X-34, 36X-8.

All exceed R. These formulas include even normalization and the
actual ternary valuations, rather than comparing values alone.

Starting at81X-19, the first OEE segment has ranks36X-8 and
81X/4-4. Each later OEO block except the last preserves or increases
the normalized rank: if its start is8M-7 with M even and divisible
by three, the two successive odd ranks are16M/3-4 and6M-4.
In the last block M is odd; only its final endpoint changes this rule.
That endpoint3^A-7 has valuation two at two and rank

    rho(3^A-7)=(3^(A-1)-1)/2.

Both the preceding minimum and this final rank exceed R. For the
second comparison use B>=42 and the exact inequality

    (9/2)*(9/8)^14 > c.

Indeed3^(A-1)/2=(9/2)*(9/8)^(B/3)*X. This proves nonpayment
at every clock through B+55, even though the companion has reached one.

## A strictly smaller companion and a literal merger

Put m=2*3^(A-1)-1. Then rho(m)=2^A, and A<B gives

    rho(m)<X<rho(p)<R.

Its first image is3^A-1, six above the actual source endpoint.
Since A=3 mod4, the source endpoint divides exactly twice and this
companion endpoint exactly once. At original source clock B+57 and
m clock2 the odd values are

    Z=(3^A-7)/4,       X1=(3^A-1)/2=2Z+3.

This is a rank-decreasing switch with one dominated odd checkpoint.
It is not, by itself, an assertion of future domination or absorption.

If j=5 mod16, then A=35 mod64. The native source word from3^A-7
is EEOEEEO and the companion word from m is OEOEEOEE. Their
respective endpoints are both

    (3^(A+2)+13)/128.

To check the guards, A=35 mod64 makes3^A-7 divisible by four but
not eight, makes v2(3^(A+1)-17)=6, and makes the common endpoint
odd. The companion word follows from v2(3^(A+1)-1)=4 and
v2(3^(A+2)+13)=7. These follow by repeated squaring modulo256.
The clocks from the two original integers are B+62 and8.

Every source rank along this seven-letter tail is one of

    (3^(A-1)-1)/2,       (3^(A+1)+47)/64.

The latter is smaller and still exceeds R: B>=72 and

    (81/64)*(9/8)^24 > c

give3^(A+1)/64>cX. No source rank decrease precedes or occurs
at this merger. The subguard is inhabited, for example by
B=97798992837532368, and all its further lifts have period
296483230216294560 in B. Thus the conclusion concerns infinitely
many exact positive originals, each with its own unchanged threshold.

## Remaining guards and controls

For all A=3 mod4, let g=v2(A+1) and
h=v2(3^(A+1)-17)-3. Taking one odd step and its actual even gap
from Z and X1 above gives odd Z1,X2 with the complete partition

    g=2:   h>=2, X2=2^(h-1)*Z1+1;
    g>=3:  h=1, 2^(g-2)*X2=Z1+1.

The second branch is a fractional relation and is not treated as
domination. The first is not claimed closed under all future steps.
Neither is thrown away, and neither changes the original source mass.

On any original n=3 mod4, the first image under each of the native
3x-1 and5x+1 maps is even. Their words therefore fail the literal OO
entry of this construction. The cycles through5 and17 for3x-1 and
through13 and17 for5x+1 receive no absorbing certificate here.
Only a literal smaller-rank reassignment has been constructed on the
displayed merger subguard; its original atom is conserved, and signed
terminal flux is charged only at an actual absorber.
