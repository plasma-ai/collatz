---
name: theory/g0_cycles/L11657_five_block_conductor_descent/_proof
desc: "Exact argument and scope of L11657."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g0_cycles/L11657_five_block_conductor_descent/_proof

***

## Exact statement

Let u be any positive exponent word of length h>=1 and clock B. Write u[s]
for u with s added to its final exponent. Set

    a=3^h, b=2^B, c=C(u), D=16 b^5-a^5>0,
    S=u[0] u[0] u[0] u[0] u[4],
    T=u[0] u[0] u[2] u[1] u[1].

Both words have counts (K,A)=(5h,5B+4). Their native forcings are equal:

    q(S)=q(T)=D/gcd(D,5c).

Consequently, for every positive odd d, S is admitted at forcing d if and
only if T is admitted at exactly the same forcing. This includes literal
unit forcing. Both actual cycles have primitive period K. At every admitted
forcing the target has strictly larger minimum and strictly smaller maximum.
The original lexicographic (K,M) decreases.

## Full conductor, including prime powers

With z=b/a, define

    F(z)=1+z+z^2+z^3+z^4,
    P(z)=1+z+z^2+4z^3+8z^4.

The source and target carries are c a^4 F(z) and c a^4 P(z). Since a is a
unit modulo D, rational notation here can be read modulo every power dividing
D. The polynomial identities

    (16z^5-1)+16(1-z)F(z)=15,

    (11-8z+168z^2+32z^3)(16z^5-1)
      +(56-64z+176z^2-304z^3-64z^4)P(z)=45

show that a common factor with D can only be 5: D is odd and prime to 3.
If 5 divides D, reduction modulo 5 gives b/a=1. Modulo 25,
(b/a)^5=1, so D/a^5=15 modulo 25 and v5(D)=1. Both F(1) and P(1) are
zero modulo 5. Therefore

    gcd(D,a^4 F(b/a))=gcd(D,a^4 P(b/a))=gcd(D,5).

Multiplying by c gives exactly gcd(D,5c) in both cases. No radical replaces
a source prime power. The usual fixed-point formula supplies every positive
odd phase and every literal edge, not just one modular anchor.

## Forward and inverse rows

For each internal position 0<=k<h, put

    X=(X_k,X_(h+k),X_(2h+k),X_(3h+k),X_(4h+k))^t,
    Y=(Y_k,Y_(h+k),Y_(2h+k),Y_(3h+k),Y_(4h+k))^t.

Then 15Y=MX, where

    M = [ 8 4 3 0 0
          0 8 4 3 0
          0 0 8 4 3
         12 0 0 2 1
          8 6 0 0 1 ].

At block boundaries, expand the carries. The source boundary carries have
coefficient vectors

    (1,1,1,1,1), (1,1,1,1,16), (1,1,1,16,16),
    (1,1,16,16,16), (1,16,16,16,16)

against (a^4,a^3b,a^2b^2,ab^3,b^4). Their positive successive differences
are 15b^4, 15ab^3, 15a^2b^2, 15a^3b, times dc/D. Expanding the five target
rotations gives M. For internal positions, the common prefix of u acts by
the same affine map. Every row sum of M is 15, so the affine translation
is preserved, establishing the rows throughout the complete orbit.

The inverse is 36X=NY, where

    N = [  32  -10  -7   29   -8
          -16   32 -10  -28   58
          116  -16  32  -40  -56
         -112  116 -16  128  -80
         -160 -112 116  -64  256 ].

Direct multiplication gives NM=540 I. These signed inverse rows recover the
literal source; positivity follows from its positive fixed-point formula.
The inverse denominator 36 is prime to D. Full conductor equivalence proves
integrality in both directions, rather than presuming it from a signed row.

At each internal position the five source values are strictly increasing,
by the boundary differences and the positive affine prefix multiplier. Each
row of M mixes at least two of them, so every target value is strictly
between the first and last source values at that internal position. Taking
global extrema proves strict inner containment.

The cyclic difference between S and its h-shift has one +4 and one -4.
A proper word period would repeat the unique +4, which is impossible.
For T that difference has one -2 and two +1 entries, again forcing the full
period. Literal odd dynamics then has primitive period K in both cases.
In particular the target is nonconstant and no repeated presentation earns
the rank decrease.

## A stronger target and its inverse defect

The offsets (0,1,0,1,2) give another strict inner target, with carry polynomial

    Q(z)=1+z+2z^2+2z^3+4z^4.

Its forward admission follows from gcd(D,F) dividing Q, but its native
conductor need not equal the source conductor. The identity

    (13+16z-8z^2+8z^3)(16z^5-1)
      +(48-32z-72z^2+48z^3-32z^4)Q(z)=35

locates the extra possible cancellation at 7. For u=(1,4), D=536811863,
the source carry has gcd 1 with D and the target carry has gcd 7. At the
target's native forcing 76687409, the inverse source is nonintegral.

For odd h the defect disappears: 2 is a square modulo 7 and 3 is a
nonsquare, so 16b^5 is a square and a^5=3^(5h) is a nonsquare. Hence 7
does not divide D. The stronger target has exactly the source conductor
on every odd-h member, including the entire resonant family.

For (h,B)=(121,191), the weaker target's maximum is below 0.534 times the
source maximum, and the stronger target's is below 0.402 times it. Both
have period 605 and the same native forcing. For (1769,2803), both still
have the full period 8845 and lower maximum. These are native examples,
not ordinary cycles.

## Controls and the remaining distance

The complete conditional result is replayed on all 2623 positive base
words with 1<=h<=5, h<=B<=2h+4 and D>0. Both literal row directions, full
conductor equality for T, strict extrema and actual periods were checked.
The stronger Q target has extra cancellation on 206 of these words; its
odd-h inverse guard holds throughout the same test.

The positive 3x-1 cycles through 5 and 17, positive 5x+1 cycles through
13 and 17, negative unit cycles, retained native controls through 13 at
forcing 11 and through 1907 at forcing 233, and the rational p=186793
control have no such five-block decomposition at their original primitive
period. The inverse conductor proof uses multiplier 3: at multiplier 5,
h=1,B=3 gives D=521163, source carry gcd 1 and T carry gcd 9. Thus its
bidirectional claim cannot be transported unchanged to that map.

Repetition is not an admission supplier. Starting from the ordinary word
(2), making five copies and adding the required final +4 gives
(2,2,2,2,6), with D=16141 and C=781. Its native forcing is 16141,
so this operation has already lost unit forcing.

Nor is the template an untested escape from ordinary transfer isolation.
S and T differ only in the cyclic interval from position 3h-1 through
5h-1, of length 2h+1. For h>=2 this is at most floor(5h/2).
The unconditional algebraic criterion in
[[theory/g0_cycles/L2823_ordinary_transfer_isolation/_index|ordinary transfer-isolation criterion]] excludes such
an ordinary admitted pair when D>2^(A-K)3^floor(K/2). Its ordinary corollary
uses its explicitly stated logarithmic hypothesis. Under that hypothesis
the present template cannot occur on a hypothetical nontrivial ordinary
cycle. The h=1 source period is in its finite checked range. The stronger
target changes a wider interval, but the same source already has T.

Thus the theorem repairs the native resonance obstruction and gives a
complete conditional block transformation with both inverse and
original-rank checks. It supplies no new implication to L526 without a
different ordinary source mechanism. Equal counts of unequal blocks do not
substitute for equal words: both admission and maximum descent can fail.
The original phase-and-exponent pair supplier, both full half cancellations
where a half exists, and coverage without a half remain open.


## Direct integrality of the forward rows

The conductor proof already proves integrality. A source-phase check explains
the denominator 15. Modulo 3, the five block-start values are equal, since
the last incoming exponent is the same modulo 2 in every block (the extra
4 does not change a power of 2 modulo 3). Modulo 5 the five block maps
are one affine map R(x)=lambda*x+tau because 2^4=1. If lambda is not 1,
then R^5=R over F_5; closure gives R(x)=x, so all block starts agree.
If lambda=1 they are x+j*tau. Every row of M has sum 15 and its
index-weighted sum is respectively 10,25,40,10,10, hence is zero modulo 5.
Thus MX is divisible by 3 and 5. The common internal prefix transports
this divisibility to all aligned phases. This checks the actual source
coordinates; it does not supply the template on an ordinary source.
