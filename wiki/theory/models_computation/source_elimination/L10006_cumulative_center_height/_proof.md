---
name: theory/models_computation/source_elimination/L10006_cumulative_center_height/_proof
desc: "A repeated seven-letter block makes the sum of successive pulled-back center heights quadratic while log A is linear; grouping that period repairs this example."
tags: []
sources: []
created: "2026-10-28T10:00:00Z"
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/source_elimination/L10006_cumulative_center_height/_proof

***

## Finite original lifts and blocking

Put W=OOEOOOE, F_m=OOOO W^m and L=4+7m. Each finite native
word determines a unique source residue modulo 2^L. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Pin its endpoint
odd to determine a residue Y modulo 2^(L+1). Its initial OOOO makes
Y=9 modulo 16. The progression A=A0+DA*j, A0=121033243190,
DA=125524238436, parametrizes all such Y residues: LTE gives
v2(3^(DA*2^r)-1)=r+4. Binary lifting therefore supplies a unique
least j in [0,2^(L-3)). Its actual A satisfies

    A=A0+DA*j<2^(L+34).

Indeed A0<DA and DA<2^37, while j+1<=2^(L-3).
The word and endpoint now belong to this one positive integer; its
future is not specified. The infinite formal word OOOO W repeated
has E-sum

    (16/81)*(172/243)/(1-128/243)=2752/9315<9.

Hence every finite prefix is blocked by L10001.

## The selected center sequence and exact denominators

Reading the seven-letter period gives a first center at 0 with k=6
and exit 10, a center at 11 with k=2 and exit 16, followed by groups
of three starts

    16+14r, 19+14r, 22+14r,  r>=0.

Their k values are 1,1,2, their exit increments are 3,3,8, and
their original odd counts are 13+10r,15+10r,17+10r. These are
identities of the periodic word; the finite lifts have the same
sequence for every center whose exit is within their prefix.

The W map is x->(243x+287)/128 with fixed point -287/115.
Pulled back through the initial four O letters, its center is
Z=81083/9315, with v3(Z)=-4. At phases 5,1,4 of W the physical
grouped centers are -421/115,-373/115,-319/115. Subtracting them
from the selected centers 1,1,-5 gives 536/115,488/115,-256/115,
respectively, all of ternary valuation zero.

At each displayed start,

    z_(s,k)=Z+(2^s/3^(o_s))*(r_k-x_grouped,s).

Since o_s>4, the second term has valuation -o_s<-4, so there
is no cancellation with Z at the prime 3. The selected physical
centers are integers; the direct formula for z_(s,k) therefore
has reduced denominator exactly 3^(o_s).

Take m=2M+2. All groups r=0,...,M-1 finish before L=14M+18.
Summing just these denominators gives

    sum_i log H(z_i)>=(15M^2+30M)log3,
    log A<(14M+52)log2.

Their ratio tends to infinity, refuting a universal linear charge.
The evidence checks the exact center schedule and denominator formula
on m=4,8,16,32,64,128; the unbounded conclusion comes from the
displayed algebra, not extrapolation of this finite panel.

## Repair and its exact scope

Treat the repeated W as one period. The rational source Z-10 has
native word OOOO W repeated. Since 0<Z<9<3^A, its form is nonzero.
The rational separation estimate displayed in L10004 gives

    v2(3^A/Z-1)<2^34 log A,

using H(Z)=81083 and log81083<12. The evidence checks the
constant and the grouped match on all six retained lifts. This
repairs the repeated-period example. It does not supply a bounded
period grouping or bounded current target height for every original.

A pulled-back target already bounds the absolute matching clock.
Summing these targets' heights repeatedly charges shared prefixes;
that sum is therefore a stronger proposed input than a bound for
one suitable current target. The conditional bounded-height phase
of L10004 supplies such a current-target bound only after finite
floor crossing and before positive carry.
