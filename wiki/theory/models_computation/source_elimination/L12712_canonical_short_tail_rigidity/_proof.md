---
name: theory/models_computation/source_elimination/L12712_canonical_short_tail_rigidity/_proof
title: "All-canonical short-tail rigidity: proof"
desc: "An original-price bound reduces every canonical donor with short exit tails to a power donor and rules out a uniform tail horizon."
tags: []
sources: []
created: 2026-10-29T16:23:09Z
updated: 2026-10-29T16:23:09Z
---

# All-canonical short-tail rigidity: proof

***

Let O(x)=(3x+1)/2 and E(x)=x/2, used only at their native parities.
A canonical rank is a positive even integer coprime to 3. Write a donor
Q=2^h u, with h>=1 and u odd and 3-free. Its first h odd letters are
literal and end at 3^h u-1. Let A be even, H>=1, A>=40H and
N=3A/2-3. Suppose Q<R<2^N and

    T^i(3^A-10)=T^l(3^h u-1),       0<=i,l<=H.        (1)

Let a,b be the respective suffix odd counts.

## Separation of the leading terms

A physical word of length r and o odd letters has numerator 3^o x+C,
where 0<=C<=3^r-2^r. Induction proves the bound: E leaves C fixed and
O at index r replaces it by 3C+2^r. Consequently

    T^i(3^A-10)=(3^(A+a)+K)/2^i,       |K|<=10*3^H,
    T^l(3^h u-1)=(3^(h+b)u+J)/2^l,    |J|<=3^H.

Equation (1) gives

    E0=2^i J-2^l K
      =2^l 3^(A+a)-2^i 3^(h+b)u,      |E0|<=11*6^H.

Put q=h+b. If q<=2H+2, then the unchanged original price gives

    2^i 3^q u=2^(i+b)(3/2)^q Q<(9/4)*9^H*2^N.

But 9^19>8^20 and A/2>=20H imply

    3^A=8*2^N*(9/8)^(A/2)>8*2^N*9^H.

The difference of the leading terms exceeds 11*6^H, since N>=57.
This contradiction gives q>=2H+3. Both leading terms are now divisible
by 3^(2H+3)=27*9^H>11*6^H, so E0=0. Unique factorization gives

    i=l,       A+a=h+b,       u=1,       K=J.          (2)

Thus every affordable canonical donor in this post-initial-run box is
a power rank, and the homogeneous and constant terms agree separately.

## Meetings before the donor finishes its initial odd run

For the actual source write

    T^i(3^A-10)+1=(3^(A+a_i)+M_i)/2^i,
    M_0=-9;       O: M'=3M;       E: M'=M+2^i.

The first source letter is O; thereafter additions 2^i are even.
Hence M_i is odd and nonzero, with |M_i|<=9*3^i. Since A+a_i>H+2,

    v3(T^i(3^A-10)+1)=v3(M_i)<=H+2.

A canonical donor meeting during its initial odd run has
Q=(2/3)^v (T^i(3^A-10)+1), with v equal to that valuation. The whole
shifted value is positive, so replacing its factor by (2/3)^(H+2) gives

    Q >= (4/9)*3^(A-H)-4 > 2^N > R.

The last inequality follows from the same growth estimate above. Such
a donor cannot pay. This includes a meeting at the end of the run.

## Ordinary instances with no uniform tail bound

Use the ordinary source family from L12433:

    D=3^23, C0=452462283127,
    N=181549864782+188286357654*j, A=2N/3+2,
    R=(2^(N+36)-C0)/D+1,       j>=0.

Its actual source clock N+36 reaches 3^A-10 and R<2^N.
For each H choose j with A=2 modulo 2^max(2,H-2), and large enough
that A>=40H. This is possible because A=A0+4*3^22*j runs through
every binary class that is 2 modulo 4. Factoring 3^(A-2)-1 gives

    v2(3^A-9)=2+v2(A-2)>=H.

Thus this one ordinary source has an actual O^H exit prefix. Its M_i
equals -9*3^i throughout. A power donor starts the shifted numerator
at zero and has a nonnegative numerator under both grammar letters.
Equation (2) would identify these numerators, which is impossible.
The initial-run argument covers the remaining donors.

For every H there is therefore an ordinary original with no cheaper
canonical donor meeting at a source exit clock at most H and a donor
tail clock at most H after its maximal initial odd run. The original
depends on H; this does not produce one infinite survivor. Unbounded
parametric tails, a long donor tail at an early source cut, and meetings
before the distinguished exit are not excluded.

The exact finite decoder additionally gives 22 power representations at
exit clock 1165 for the distinguished parameter in the retained source
asset, all first meeting at 1165. Their odd counts are

    561,562,563,564,567,568,569,570,571,572,573,574,575,576,577,578,
    581,582,583,584,585,586.

The parameters j_star+2^256 and j_star+2^1160 have none at that clock.
An earlier affine-zero merger would persist to 1165, so (2) extends
these complete finite decisions to all canonical donors in that box.
The evidence recomputes all odd-count candidates, using modular powers;
it never constructs 2^N or 3^A.

## Controls and standing

This is a classification and obstruction, not a termination argument.
The positive ordinary original, canonical unit u, full price and actual
parity words are essential. The shifted odd rule has zero constant for
3x+1; it has constant -1 for both 3x-1 and 5x+1, so the zero-start
grammar and negative-shadow argument must change. The four nontrivial
control cycles remain literal cycles in the evidence.
