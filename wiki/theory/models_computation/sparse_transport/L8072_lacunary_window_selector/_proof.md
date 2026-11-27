---
name: theory/models_computation/sparse_transport/L8072_lacunary_window_selector/_proof
title: "Lacunary window selection has a finite source ceiling — proof"
desc: "Proof of lacunary window selection has a finite source ceiling."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T20:01:35Z
---

# Lacunary window selection has a finite source ceiling — proof

## Coordinates and divisibility

Put delta=Md. Multiplication of the y recurrence by M gives

    B Y_(i+1)=A Y_i+delta epsilon_i,
    rho Y_i<=Y_(i+1),
    Y_i+d<=rho^i(Y0+d).

If integral c_m satisfy sum c_m epsilon_(m+j)=0 for 0<=j<w,
then Z_j=sum c_m Y_(m+j) obeys B Z_(j+1)=A Z_j for these j.
Since gcd(A,B)=1, B^w divides Z0. All states belong to the same actual
integer path; a freely chosen word without its source is not enough.

## Lacunary selection

Map each a in {0,...,T}^s to the w integers
sum_(j<s) a_j epsilon_(pj+k), 0<=k<w. There are (T+1)^s inputs
and at most (sT+1)^w outputs. An equal-output pair gives nonzero
b in [-T,T]^s and a window relation. If j* is its last nonzero index,

    |sum b_j Y_(pj)| >= Y_(pj*)[1-Tq^p/(1-q^p)] > 0,
    |sum b_j Y_(pj)| <= T Y_D/(1-q^p).

The first bound uses |b_(j*)|>=1 and positivity of the Y_i. Divisibility
then proves the stated inequality.

## Certified finite range

Use T=2,p=4,w=2^55 and s=1392829514098321040. The evidence checks
3B^4<A^4 and s log(3)>w log(2s+1) by rational logarithm intervals.
After substituting Y0+d<7MR, it certifies

    63w+log2(1-q^4)-1-4(s-1)log2(rho)-log2(7M)
      > 49000000000000000.

For completeness, the interval algorithm writes x=2^e m with 1<=m<=2,
sets z=(m-1)/(m+1), and uses the first 72 terms of
log m=2 sum_(k>=0)z^(2k+1)/(2k+1). The positive omitted tail is at most
2z^145/[145(1-z^2)]. All comparisons use rational endpoints. No enormous
power with the displayed s as exponent is constructed. The exact parameter
tuple, not a decimal optimization, is the certificate.

## Ceiling for the whole box class

Let r0=log2(rho). The hypotheses give p r0>log2(T+1) and
s log2(T+1)>w log2(sT+1). Since s>1, keeping the term -log2 T yields

    C < w[63-log2(sT+1)]+log2(1+1/T)
      <= w[63-log2(sT+1)]+1.

If C>0, then sT+1<2^(63+1/w)<=2^64. Also s>w: s=1 cannot satisfy
the pigeonhole inequality, and for s>1 its output alphabet sT+1 exceeds
T+1. Hence w<2^64 and C<63*2^64+1. If C<=0 the conclusion is immediate.
The finite source range cannot imply an asymptotic lifetime bound as
R tends to infinity. This ceiling applies to this box selector class.
