---
name: theory/models_computation/L9617_source_derived_doubled_splice/_proof
title: "Argument for L9617"
desc: "source-derived doubled words and a fully priced native splice."
tags: []
sources: []
created: 2026-10-29T08:05:08Z
updated: 2026-10-29T08:05:08Z
---

# Argument for L9617

***

## Full paired arithmetic

Assume 1<=k<=p. For two type(p,k) words, composition gives S_uv=A*S_u+Q*S_v
and divisor Q^2-A^2=D*H. Since D,H are odd and
any common factor divides both 2Q and 2A, gcd(D,H)=1. Also A is a unit
modulo both factors. Reducing the numerator modulo D and H gives

    D*H | d*S_uv
      iff D | d*(S_u+S_v) and H | d*(S_u-S_v).

For a native offset the exact reduced moduli are D/gcd(D,d) and
H/gcd(H,d); every valuation is retained. A positive integral fixed
point has all native integer phases: the unique parity lift modulo 2^(2p)
is the given word, or equivalently odd-denominator persistence forbids
an integer cut from acquiring a nonintegral phase. This does not hold
merely because one common target factor has been paid. The condition k>=1
is needed for positivity: all-zero words pay the algebraic congruences but
have fixed point0.

Writing the cuts as X+t1 and X+t2 gives

    m=t1+t2=d*(S_u+S_v)/D-2*X,
    n=t2-t1=d*(S_u-S_v)/H,
    t1=(m-n)/2, t2=(m+n)/2.

The two quotients have the same parity; there is no extra half-integrality
condition. These are decoder identities, not an existence theorem.

A cyclic length 2p word with 2k ones has a length-p window containing k
ones. Opposite window counts sum to2k, and successive counts differ by
at most1. Thus some count equals k. Rotation to that cut proves
completeness of the unrestricted half-word enumeration. Identical halves
must be included: a smaller cycle whose least period divides p could be
an admissible descent.

## Exact transmission from one complete source

At odd cuts B,C of one source, write the ordered one positions as
s_j,v_j, for 0<=j<k. The numerator is

    S_B=sum_j 3^(k-1-j)*2^s_j.

Assign each pair of positions s_j,v_j to u and v in either order,
requiring both resulting position rows to remain strictly increasing.
Termwise addition proves S_u+S_v=S_B+S_C. For an ordinary unit source
D divides both source numerators, so the entire first paired congruence
is paid. For native offset d only D|d*(S_B+S_C) follows. This argument
uses actual coupled source words, not independent residue samples.
The new-factor congruence and all caps are still unproved requirements.

## Source-only geometric construction

For all ordered pairs of actual odd cuts, use the complete integer-crossing
cells of [[theory/models_computation/L9613_cumulative_rounding_certificate/_index|L9613]]. In each cell choose floor or ceiling of
(1-theta)*s_j+theta*v_j, preserving strict order. Allow the two halves
to come from different pairs and different cells, all from this one source.
Join the exact paired congruences, then check every phase below the source
maximum. This defines a finite family from the source alone.

For offset 233 take the source word1011111110000 at 1489. Its phases are

    1489,2350,1175,1879,2935,4519,6895,10459,15805,23824,11912,5956,2978.

Choose u=1110110101100 from B=1011111110000,
C=1111100001011 at theta=7/24. The cumulative position data are

    B: 0,2,3,4,5,6,7,8;
    C: 0,1,2,3,4,9,11,12;
    u: 0,1,2,4,5,7,9,10.

Choose v=1000111101110 from the same B and C=1000010111111
at theta=7/12:

    C: 0,5,7,8,9,10,11,12;
    v: 0,4,5,6,7,9,10,11.

Both C words are actual cuts of the one source. Every displayed position
is an allowed floor or ceiling. The arithmetic is

    D=1631=7*233, H=14753,
    S_u=10489, S_v=39995,
    S_u-S_v=-2*14753, S_u+S_v=50484=7*7212.

The concatenated ordinary native phases are

    3839,5875,8929,13510,6755,10249,15490,7745,11734,5867,8917,13492,6746,
    3373,5176,2588,1294,647,1087,1747,2737,4222,2111,3283,5041,7678.

All parities and closure hold. The least period is 26 and the maximum
is 15490<23824. The source-only family has 676 half words,102 paid
unordered pairs,17 distinct native necklaces and 15 strictly capped
necklaces. Fourteen capped outputs are squares of period 13 words, and
one is this primitive target. These finite counts do not imply any
universal supply. The new factor 14753 is coprime to233 and paid by the
literal difference. The source factor 233 is paid by the offset: the sum
is 1554 modulo 1631. Dividing every label by 233 does not give a unit
integer cycle.

## Proper source arc and every seed cost

Rotate the target to its minimum 647 and write the word as U0, where
U=1111011101110110101100100. Retain the proper source arc R=0
from m=23824 to n=11912. With A_U=43046721, Q_U=33554432,
d*S_U=15568206521, the signed decoder gives

    Delta=2*Q_U-A_U=24062143,
    J=Q_U*m-A_U*n-d*S_U=271060040895=Delta*11265,
    h=11265 in (634843817/59049,11912),
    Z=n-h=647.

The interval uses every phase, including both sides of the splice.
By [[theory/models_computation/L9605_terminal_word_completion/_index|L9605]] the least permissible power-endpoint seed is

    y=(2^17618471-15568206521)/43046721,
    c=2^17618446,
    t=(647-y)/33554432 < 0.

Exact lifting of 2^e=d*S_U modulo 3^16 gives the least permissible
exponent e=17618471. No floating-point logarithm or materialization
of that power is needed. Each prefix is evaluated as

    (A_j*2^e+d*(A_U*S_j-A_j*S_U))/(A_U*Q_j).

Comparing these integer affine forms proves the maximum occurs after 15
steps and equals

    (531441*2^17618471-1225371726839808)/1410554953728.

The ordinary seed is enormous; its cost is not discarded because the
final target contracts. The separate literal unit-prefix control
U=11011010 has canonical exponent 158 and a151-bit seed. It is not an
offset 13 seed assertion.

## Two-site realization and its scope

The same target also arises from the fixed layout
B1=0101111,R1=1,B2=1100,R2=0, with replacement signatures(12,9)
and(12,6). Matching modulo 7 gives local class sizes30 and 134.
Using base intercepts19171 and 937, the complete quotient is

    S/7=7512695+2187*e1+8192*e2,
    N=Delta/gcd(Delta,233)=103271=7*14753.

The coordinates e1=4069,e2=327 give14753*1294, corresponding
to C1=011110111011,C2=011010110010. Of4020 local pairs two are
integral and one satisfies the cap. Only2850 of 14753 cofactor residues
occur; even residue 1 is absent. Dropping the separate local-match filters
and joining the complete numerator over220*924 pairs gives exactly three
native primitive targets, with extrema(647,15490),(727,28036),
(1015,16624). The last passes the cap while failing the separate local
matches. None pays the full unit divisor.

The fixed two-site layout is a certificate calibrated from a target,
not an independent source-only layout selector. The cumulative-position
construction above supplies the source-only construction of the647 target.
