---
name: theory/g2_divergence/L4859_half_source_paid_anchors/_proof
title: Paid rational anchors on actual half-source departures — proof
desc: Complete argument, hypotheses and limitations of the claim.
tags: []
sources: []
created: 2026-10-27T14:20:00Z
updated: 2026-10-27T14:20:00Z
---

# Paid rational anchors on actual half-source departures — proof

***

Put T(z)=z/2 or (3z+1)/2 according to parity. On a rational with
odd denominator, parity is that of its reduced numerator. The two
branches preserve positivity and odd denominator.

## The complete first departure

Repeated odd steps give T^r(n)=3^r u-1 and
T^(r-1)(h)=3^(r-1)u-1. Their next even steps give

    z=T^r(h)=(3^(r-1)u-1)/2,
    X=T^(r+1)(n)=(3^r u-1)/2=3z+1.

If z is odd, X is even and T(X)=T(z). If z is divisible by four,
the actual words 10/00 take X=3^b z+1 to
X'=3^(b+1)(z/4)+1, Y'=z/4. Hence exactly q=floor(v2(z)/2)
such loops lead to X=3^(q+1)y+1, y=z/4^q.

For v2(z)=2q, y is odd and q>=1. The actual bits 0/1 give
Y'=(3y+1)/2 and X'=3^q Y'+(1-3^q)/2. This is not the
q=0 merger: n=11,h=5 reaches (10,1), then (5,2).
For v2(z)=2q+1, y=2 modulo four; the actual words 11/01 give
Y'=(3y+2)/4 and X'=3^(q+2)Y'+(7-3^(q+2))/2.
Both Y' are two modulo three. All clocks remain one apart and h
remains the original (n-1)/2.

## Clearing the first two centers and paying their originals

The escape relation is X=3^a(Y-c), where
c=(3^a-kappa)/(2*3^a) is positive, less than 1/2, and has exact
ternary denominator 3^a. An even rational step cannot last forever
because a positive nonzero numerator has finite binary valuation.
Each odd step removes exactly one factor of three while any remain:
if c=p/3^b in lowest terms, the new numerator before binary
cancellation is p+3^(b-1), prime to three when b>1; the b=1
step clears the final factor. Thus the first integer M is positive,
arrives in finite time, and uses exactly a odd steps. An odd step
multiplies c+1 by 3/2; an even step does not increase it. Therefore

    M+1 < (3/2)^(a+1).                                  (1)

At the actual pre-exit input after q loops, direct substitution gives

    X_q=alpha(n+1)+beta,
    alpha=3^(r+q)/2^(r+2q+1),
    beta=1-3^(q+1)/2^(2q+1)<1.

If X_q>=n and n>=3, then alpha>=(n-1)/(n+1)>=1/2. Hence
3^(r+q)>=2^(r+2q) and q<3r/2: at q=3r/2 the square of this
ratio is (243/256)^r<1, and increasing q decreases it.
Since a<=q+2, for r>=15 equation (1) gives

    M+1 < (3/2)^(3r/2+3) < 2^r <= n+1.

The strict comparison holds at r=15 because 3^51<2^81, and
propagates because 27<32. For r=2,...,14, enumerate the finite q
with 3^(r+q)>=2^(r+2q), using the exact rational iteration just
defined for (q+2,7) and, when q>=1, (q,1). The maxima are:

| r | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| max M | 3 | 4 | 4 | 7 | 7 | 7 | 12 | 12 | 12 | 12 | 12 | 16 | 16 |

The evidence reproduces this finite part of the proof, with explicit
termination guards. Every entry is below 2^r-1 except r=2, M=3.
Here n=3 is a direct merger, and every escaping r=2 original is at
least 11. Thus M<n in all cases claimed. No assertion that these
anchors converge is used. They need not be powers of two: a=6,
kappa=1 gives c=364/729, word 0011001111, and M=6.

## A further original price without a floor

On the actual initial word 1^r011, r>=2, the pair at clocks
r+3,r+2 is X0=9Y0-1, Y0=(3^r u+1)/8. While Y is even,
the input is odd, so each actual 1/0 step increases the exponent
in X=3^b Y-1. After v2(Y0) such steps, the actual 0/1 step gives

    X=3^a Y-(3^a+1)/2,
    a=v2(Y0)+1,

at clocks r+a+3,r+a+2. Its positive center
c_a=(3^a+1)/(2*3^a) again clears after exactly a odd steps, at M_a.
The same height estimate now gives

    M_a+1 <= (3^(a+1)+1)/2^(a+1).                      (2)

Let N=n+1=2^r u. Since 2^(a+2) divides 3^r u+1,
2^(a+1)<3^r u. The exact inequalities (3/2)^5<2^3,
3^3<2^5 and 9^3<(15/4)^5 imply

    (3^r u)^(3/5) < (15/16) 2^r u,

first at r=2,u=1, then for every r>=2,u>=1: increasing r multiplies
the ratio by 3^(3/5)/2<1, and increasing u multiplies it by u^(-2/5).
Using a>=1 and N>=4 in (2),

    M_a+1 <= (3/2)^(a+1)+2^(-a-1)
           < (3^r u)^(3/5)+1/4
           < (15/16)N+1/4 <= N.

Thus 0<M_a<n with no source-floor hypothesis and no small exceptions.
For n=27 this gives a=4, M_a=1, and the actual pair X=121,Y=2
at clocks 9,8. Its input is odd, so the following reset is unavailable
at that cut. The anchor is not always one, even on the terminal family:
a=28 gives M_a=12. At a=8 it is 3, not a power of two.

## Literal reset, integrality and scope

For any center c above, let w be its actual rational prefix of length
ell ending at its first positive integer M. If the actual X supplies
ell zeros, the equation X=3^a(Y-c) forces Y=c modulo 2^ell in
the odd-denominator rationals. Inverse branches, or induction on
parity, show that Y follows the same word w. Its weight is a, so

    T^ell(Y)=3^a(Y-c)/2^ell+M=X/2^ell+M.

Both sides now refer to actual ordinary orbits from the fixed originals.
The new integer M has separately been paid against n before it is used.
This neither assigns w to an arbitrary actual Y nor forces the required
zeros. A later occurrence of X=3^aY-(3^a+1)/2 need not have the
original identity 2^(a+2) dividing 3^r u+1. Its price is still open.

For 3x-1 a positive rational clearing argument may fail at positivity;
for example the positive center 1/9 follows to -1 under that signed
map. For 5x+1 its initial ternary denominator need not clear at all.
These arguments use the positive-one correction and multiplier three;
the existence of a paid anchor alone proves no convergence or H2.
