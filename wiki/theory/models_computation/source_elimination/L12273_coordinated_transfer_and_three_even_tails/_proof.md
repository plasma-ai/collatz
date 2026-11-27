---
name: theory/models_computation/source_elimination/L12273_coordinated_transfer_and_three_even_tails/_proof
title: "Coordinated transfer and complete three-even tails: proof"
desc: "A native half-endpoint identity permits coordinated cancellation, but an exact unrestricted-odd tail classification isolates its price guard."
tags: []
sources: []
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:10:00Z
---

# Coordinated transfer and complete three-even tails: proof

***

## Coordinated transfer

For r>=b>=1, direct composition gives

    beta_(EE O^r)=3*2^r,
    beta_(O E O^(b-1) E O^(r-b))=3*2^r+3^b*2^(r-b).

The words have the same length and O count. Only three E-gap coordinates
change, yet the difference of biases has arbitrarily large ternary
valuation as b increases. This is a coefficient identity, not a general
native replacement: for b<r the endpoint difference is
(2/3)^(r-b), which is nonintegral if the first endpoint is integral.

At b=r the second endpoint is one less than the first. Removing its
final E gives the formal identity

    F_(O E O^(r-1))(H)=F_(EE O^r)(H)/2.

If 3^r divides 4H-3, the left word is native: in particular 3 divides
H, and its final numerator after the first O and E has the required
remaining factor 3^(r-1). Alternatively, an inverse nonintegral divisor
cannot be repaired later: a reduced denominator 3^j persists under
E and gains one power under O. Final integrality forces all prefixes to
be integral. Native letters preserve shifted positivity H>=2.

The first endpoint is X=2^r(4H-3)/3^r. Since 4H-3 is odd and has
exact valuation r, X is canonical and v2(X)=r. For r>=2 its half is
also canonical. This proves the first assertion with its native domain.

## The ordinary prefix state

For H=(27R+12)/16 the congruences on R give

    v3(H)=1,
    H-3/4=27R/16,
    H-75/64=27(4R-1)/64.

Both R and H are ordinary integers; R is canonical. Direct composition
then gives

    F_(EE O^3)(H)=2R,
    F_(O E O^2)(H)=R.

From R, no O can ever occur: E^k(R)=2^k(R-1)+1 remains 1 modulo 3.
Every such continuation has rank at least R. From 2R, one E gives
4R-1. Its full O run has length z and endpoint

    Qz=(4R-1)(2/3)^z.

This endpoint is canonical. If z<=3, Qz>=8(4R-1)/27>R for R>=2;
if z>=4, Qz<=16(4R-1)/81<R. It remains to prove no other tail with
at most three E letters pays.

## Four-trit classification, with no odd-count bound

The empty word is not canonical since 3 divides H. Every nonempty
canonical endpoint word ends in O, because E has odd output. For a word
with r O letters and three E letters, record the E positions as numbers
of preceding O letters, 0<=a<=b<=c<=r-1. Its bias is

    beta=3^a*2^(r-a+2)+3^b*2^(r-b+1)+3^c*2^(r-c).

Put t=3/2, using invertible powers of 2 in ternary congruences. If r>=4,
full endpoint integrality requires, modulo 81,

    4t^a+2t^b+t^c=8H=6+t^3.

The second equality uses R=1 modulo 3. All cases can be resolved by
valuation, including positions greater than four:

- If a=0, reduction modulo 3 forces a=b=0<c. Then t^c=t^3
  modulo 81 forces c=3.
- If a>=2, the left side is divisible by 9, whereas the right side
  has valuation one.
- If a=b=1<c, the left side is again divisible by 9. If all three
  positions equal one, its difference from the right side is 9/8.
- Otherwise a=1<b, and subtraction of 6 gives
  2t^b+t^c=t^3 modulo 81. For b<c, valuation forces b=3,
  whose leading ternary unit 2 differs from the required unit 1.
  For b=c, valuation forces b=2, but 3t^2-t^3=27/8 is nonzero
  modulo 81.

Thus the only possibility is (a,b,c)=(0,0,3), or EE O^3 E O^(r-3).
It is native precisely when r-3<=z, and canonical precisely when
r-3=z. This proves the classification for three-E words with r>=4.

## At most two E letters

With no E, v3(H)=1 allows at most one O. With one E at position a,
survival through two O letters forces a=1 by the valuation of 2H.
The condition is H=3/4 modulo 3^r. Since H-3/4 has exact valuation
three, at most three O letters occur; the three-O case is exactly R.

For two E positions a<=b and r>=4, admission would require

    2t^a+t^b=4H=3+27R/4 modulo 81.

If a=b=0, the difference has valuation three and is nonzero modulo 81.
If a=0<b, the left side is a ternary unit. If a>=2 or a=b=1, it
is divisible by 9, whereas the right side has valuation one. The only
remaining case a=1<b forces b=3, but 27/8 differs from 27R/4 modulo
81 because R=1 modulo 3. Hence no such word survives four O letters.

## The shorter cases and price

Among formal words with r O and s E, moving every O before every E
minimizes the endpoint. Indeed F_EO(H)-F_OE(H)=1/3. Hence

    F_W(H)>=2^s(2/3)^r H-(2^s-1).

For (s,r)=(3,<=3), (2,<=3), (1,<=2), and (0,<=1), the respective
lower bounds are 4R-47/9, 2R-19/9, 3R/2-1/3 and 9R/8+1/2.
They all exceed R for R>=28. The sole remaining case with one E and
three O gives equality R, not payment. Together with the four-trit
classification and the exact Qz price, this proves the entire assertion.

## Scope, integrality and controls

The proof fixes an ordinary R and admits only complete integer paths.
It places no restriction on O count and no requirement to preserve lower
trits during an edit. It freezes the initial H and the three-E allowance.
A fourth E, an earlier prefix change or a different actual cut lies outside
its conclusion. The shifted control maps have odd inverses (2H+2)/3
and (2H+2)/5, so these particular identities do not transfer unchanged
to their cycles. The result excludes no control cycle and claims no
unrestricted termination theorem.
