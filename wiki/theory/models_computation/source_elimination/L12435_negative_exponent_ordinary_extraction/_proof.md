---
name: theory/models_computation/source_elimination/L12435_negative_exponent_ordinary_extraction/_proof
title: "Removing the rational prelude while retaining price and clocks"
desc: "Final integrality forces a unique finite rational prelude, whose first ordinary point gives an explicit canonical head below the original price."
tags: []
sources: []
created: 2026-10-29T13:35:00Z
updated: 2026-10-29T13:35:00Z
---

# Removing the rational prelude while retaining price and clocks

***

All actual source and donor orbits in the conclusion are orbits of positive
ordinary integers. Rational numbers are used only to construct the finite
entrance that is then discarded.

## Integrality fixes the prelude

For H=x+1 the two formal letters are H -> 3H/2 and H -> (H+1)/2.
A word of length i with b odd letters, starting at x=3^F-1, therefore
has final shifted value

    (3^(F+b)+M_V)/2^i,

where M_V starts at zero. The source's corresponding expression is
(3^(A+a)+M_U)/2^i. Under the hypotheses these two values are identical
positive integers, with F=-m.

The initial rational 3^(-m)-1 has odd denominator. At any step with odd
denominator there is a unique letter that retains odd denominator: its
parity is that of the numerator, since the denominator is odd. The wrong
letter introduces a factor 2 in the reduced denominator. Once the
2-adic valuation is negative, either subsequent letter decreases it by
one, so the denominator can never become odd again. Final integrality
therefore forces every letter of V to follow this unique rational parity
orbit. No freely chosen formal bits remain.

Write a pre-integer value as n/3^d with d>0 and 3 not dividing n.
The letters have the exact updates

    E: (n,d) -> (n/2,d),
    O: (n,d) -> ((n+3^(d-1))/2,d-1).

For d>1 the new numerator after O is still nonzero modulo 3. Thus exactly
m odd letters remove the denominator of the starting value
(1-3^m)/3^m. Since b=A+a+m>=m, V includes that integer entrance.

The prelude is finite independently of a proposed word. Before the last
odd letter, the numerator is nonzero, and |n|<3^m throughout: both
updates preserve this bound. Every consecutive even run has length at
most 2m-1, since 3^m<2^(2m). Hence the m odd letters occur by clock
tau<=2m^2. Let p_m be the integer reached there.

## Ordinary positivity and a price bound

Initially 0<H=3^(-m)<1. Both shifted letters preserve H>0. After k odd
letters, irrespective of the even letters, induction gives

    0<H<(3/2)^k.

An even letter cannot increase H beyond a bound at least 1, and an odd
letter multiplies it by 3/2. At the integer entrance,

    0<p_m+1<(3/2)^m.

Thus p_m>=0. If p_m=0, the remaining native ordinary orbit would stay at
zero, contradicting the positive source endpoint. Under the matching
hypothesis p_m>=1.

Write p_m=2^e u with u odd, and let v=v3(u+1). The canonical rank

    Q=(u+1)*(2/3)^v

is a positive even integer not divisible by 3, and its head reaches u by
v literal odd steps. In particular

    Q<=u+1<=p_m+1<(3/2)^m<=R.

This pays the original R. The rational starting value is never substituted
for a positive ordinary donor.

## Both literal clocks

The original matching word gives

    T^i(y)=T^(i-tau)(p_m).

If i-tau<e, append the necessary common even steps; otherwise none are
needed. With i'=max(i,tau+e), the common endpoint is

    T^(i')(y)=T^(i'-tau-e)(u)
             =T^(v+i'-tau-e)(Q-1).

The last clock is nonnegative. Restoring the original source prefix gives
exactly T^(s+i')(R-1)=T^(v+i'-tau-e)(Q-1). Every letter after the
integer entrance, and the independent canonical donor prefix, is an
ordinary positive parity step.

## A complete example and the coverage limit

For m=42 the unique rational prelude has length 73 and 42 odd letters,
and its first integer is p_42=412. Append EEOOO to reach 350: the actual
ordinary segment is

    412 -> 206 -> 103 -> 155 -> 233 -> 350.

Take y=350*2^78=105781009216280052786790400, A=3, and
c=27-y=-105781009216280052786790373. Its actual source word U is
E^78, with a=0. The constructed V has length 78 and b=45, so
A+a-b=-42. Both shifted numerators equal 351*2^78-27.

The canonical original is R=47013781873902245683017956. Its two
literal odd steps reach y. The extracted donor is Q=104, with e=2
and v=0, and the complete merger is

    T^80(R-1)=T^3(103)=350.

The exact price 3^42<2^42 R is checked with integers. This example has a
large negative c; it is not an example with c=10 and is not a new payment
of the fixed packet source.

The max in i' is needed. At m=6 the rational prelude ends at p_6=4
at tau=13. Take A=0, y=4*2^13 and U=E^13. The canonical original
R=14564 reaches y after two odd letters. The formal match is at value
4, but the extracted Q=2 starts at 1. Here e=2, v=0, so i'=15 and
the actual merger is T^17(14563)=T^0(1)=1. The two appended even steps
are necessary for this chosen ordinary entrance.

For any matching word with A>=0, negative F requires b=A+a+m<=i,
and therefore i>A. For the packet family A is of order N, while the
retained payer uses only 1165 exit letters. The extraction is a possible
long-clock repair, not a way to assume a missing short-clock donor guard.
For each tested p_m>0, replay to 1 defines d(p_m)=s(p_m)-2o(p_m).
Including its discarded prelude, the formal donor's terminal charge is
2(-m)-(tau-2m+d(p_m))=-tau-d(p_m). The first test on 1<=m<=512
finds no charge 9 that could repair
[[theory/models_computation/source_elimination/L12434_positive_affine_power_obstruction/_index|the source 719 obstruction]];
that test leaves every larger m open. More generally no theorem supplies
a matching word with the required original price, for c=10 or for
arbitrary canonical R.

## Controls

For the map with odd letter (mx+kappa)/2, the shifted odd letter is
(mH+kappa+2-m)/2. Its constant is -1 for both controls 3x-1 and 5x+1,
so neither the zero-start numerator language nor the positive-H argument
has the same form. For instance the 3x-1 rational prelude starting at
3^(-1)-1 reaches -1, not a positive ordinary donor. The complete cycles
through 5 and 17 for 3x-1 and through 13 and 17 for 5x+1 remain cycles
under their own letters. No termination or cross-cycle merger is inferred.
