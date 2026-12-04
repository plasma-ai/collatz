---
name: theory/models_computation/source_elimination/L10036_negative_cycle_defect_height/_proof
desc: "Negative-cycle defect height and complete additive-center exclusion."
tags: []
sources: []
created: "2026-10-29T15:30:00Z"
updated: 2026-10-29T15:40:53Z
---

# theory/models_computation/source_elimination/L10036_negative_cycle_defect_height/_proof

***

## Integer height from the cycle defect

Let S be the positive 3x-1 shortcut map. For a trajectory reaching
5,7,10, put sigma(5)=1,sigma(7)=2,sigma(10)=3 and

    D(L)=3b-2t-sigma(S^t(L))

at any time t on that cycle, with b odd letters. An odd step adds one
to 3b-2t and increases sigma by one; the even step 10->5 subtracts
two from both. Thus D is well-defined.

Among the integers 1,...,10, precisely 5,7,9,10 reach this cycle,
with defects -1,-2,-3,-3. The others directly reach 1. These finite
orbits also verify L^3<1000*3^(-D(L)) for those four values.

For L>10 that reaches the cycle, stop at its first J<=10. All preceding
values are positive integers >=11. Every odd multiplier (3-1/x)/2 is
at least 16/11, and every even multiplier is 1/2. If this prefix has
s letters and o odd ones, set d=3o-2s. Multiplying gives

    J/L >= [(128/121)^s*(32/11)^d]^(1/3).

Since J<L and 128/121>1, d<0. Also D(L)=d+D(J), with D(J)<=-1.
Therefore

    D(L)<=-1,
    L^3 <= 1000*(32/11)^(-d)*(121/128)^s
         < 1000*3^(-d) < 1000*3^(-D(L)).        (1)

This is conditional on reaching the specified cycle. It neither excludes
that positive control cycle nor asserts convergence of other S orbits.
The positive integral lower bound 11 is essential to this argument.

## Rational denominator clearance

Let y=a/3^p>0 be reduced, p>=1, and suppose its native rational S
trajectory reaches the cycle with total defect D>=0. A nonpositive
S center stays nonpositive, so all this trajectory's values are positive.
Each odd step reduces the exact ternary denominator by one. At the first
integer landing L, clock s, precisely p odd steps have occurred. Hence

    s>=p, D=3p-2s+D(L), s<=floor((3p-1)/2).     (2)

For that prefix the affine identity is

    y=(2^s*L+C)/3^p,
    0<=C<=2^(s-p)*(3^p-2^p).                  (3)

Indeed if the odd positions are i_0<...<i_(p-1), then
C=sum 3^(p-1-r)*2^(i_r). Placing all p positions as late as possible
maximizes this sum and gives (3). From (1)-(2),

    (2^s*L/3^p)^3 <1000*(8/9)^s/3^D <=1000.

Combining with (3) and s-p<=floor((p-1)/2) yields

    y<10+2^floor((p-1)/2).                    (4)

## Complete additive-center exclusion

Put c=-452462283127/94143178827, whose reduced denominator is 3^23.
For every positive integer delta the center c-delta is negative and
has that same reduced denominator. Negation intertwines its native
3x+1 orbit with the rational S orbit of y=-c+delta, preserving parity
and the corresponding cycle defect.

If that defect were nonnegative, (4) would give y<2058. Since
4<-c<5, every possible positive integral delta lies in 1,...,2053.
The complete exact calculation in the shared evidence decides this
finite domain with no unresolved trajectory cutoff:

| Native 3x+1 center outcome | Number of offsets |
|---|---:|
| Reaches a nonnegative value | 1211 |
| Enters a different negative integer cycle | 469 |
| Reaches -5,-7,-10 with negative defect | 373 |

The numerator/denominator counter computes all 2053 trajectories, and
a separate exact Fraction replay checks every outcome and each cycle
defect. Reaching a nonnegative value permanently excludes a negative
cycle; a different repeated integer cycle excludes it as well. Thus
none of the finite candidates has the proposed nonnegative defect.
Together with (4), this proves the exclusion for every delta>=1.

## What this excludes, and what it leaves open

For the final clause take any M>=34 for which n=P0+c and n-delta
are positive integers, where P0=2^M/3^23.
The source center c reaches -5 at clock 34 with 23 odd letters,
so its cycle defect is zero. For additive donor n-delta, both initial
homogeneous coefficients are one relative to P0=2^M/3^23. A formal
merger equates both transported affine parts separately. Equality of
3^b/2^s and 3^o/2^t forces s=t and b=o. Equality of the rational
centers then makes their later native center paths coincide and gives
the donor the source's defect zero, contrary to the exclusion above.
Before the binary drain these center paths are the actual integer
prefixes whenever the donor is positive. Thus there is no such formal
additive payment. Unequal-affine literal equalities and post-drain
meetings are not excluded.

For example delta=4 has defect -3 and yields the later germ 3^(A-1)-10.
It actually merges at relative clock 384 on the retained P32 original;
the P1024 germ has no equal-relative-clock formal merger through 512,
a finite statement only. Other donors already pay those originals earlier.

There is also a restricted use in a strict quotient center of denominator
3^(k+23). A relative zero defect means its total defect is 3k-2u.
If it first becomes an integer at clock s, then

    D(L)=2*(s-u)-69<=-1,  s<=u+34.

This bounds the first integer landing only. It does not bound cycle-entry
time, k, u, inverse excursion, or the clocks of arbitrary actual mergers.
No universal source-dependent payment theorem follows.
