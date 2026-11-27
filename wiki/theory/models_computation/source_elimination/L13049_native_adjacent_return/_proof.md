---
name: theory/models_computation/source_elimination/L13049_native_adjacent_return/_proof
title: "An unbounded adjacent return and its exact price: proof"
desc: "A native burst returns an adjacent pair, with an explicit guarded contraction and an infinite family on which the maximal immediate contraction still exceeds the unchanged entry."
tags: []
sources: []
created: "2026-10-30T01:15:49Z"
updated: 2026-10-30T01:27:00Z
---

# An unbounded adjacent return and its exact price: proof

***

Let Z=3^(h-1)u=25 modulo 32. At common clock h the native paths from
x=2^h u-2 and x+1 reach Z-1 and 3Z-1: the words are E O^(h-1)
and O^h. Both then take E. Their next letters are E and O, giving
(w,9w+2), where w=(Z-1)/4=6 modulo 8. The final EOO and EEE give

    (9w+10)/8=R+1,   (9w+2)/8=R,
    R=(3^(h+1)u-1)/32.

Every intermediate parity is fixed by the guard on Z. The source odd
count minus the head odd count is -1 through the first h+1 letters,
then -2,-2,-1,0. Thus the first positive equal-odd-count clock is h+5.
The original entry comparison is

    32*(R-x)=(3^(h+1)-2^(h+5))*u+63.

It is positive for every h>=6, so the first return alone cannot serve
as a universal decreasing rank.

## The complete immediate contraction and its price

For a positive R=1 modulo 4, native words OE and EO send R,R+1 to
an adjacent pair with minimum (3R+1)/4. The transformation multiplies
R-1 by 3/4. Thus precisely s=floor(v2(R-1)/2) successive such
contractions are available, and their final minimum is

    M_s=1+3^s*(R-1)/4^s.

The valuation is finite: 3^(h+1)u cannot equal 33 when h>=1. After s
steps the new minimum is not 1 modulo 4. Direct subtraction gives

    2^(2s+5)*(M_s-x)
       =(3^(h+s+1)-2^(h+2s+5))*u
         +3*2^(2s+5)-33*3^s.

For the sufficient guarded decrease in the statement, its congruence
implies 4^j divides R-1 and also recovers the original Z=25 modulo 32
guard. Thus at least j contractions are native. The coefficient of u
in the preceding subtraction, with j replacing s, is at most
-2^(h+2j+4). The positive constant is below 3*2^(2j+5). For h>=3
and u>=1 their sum is strictly negative. Therefore M_j<x.
The required j always exists, since each increment changes the leading
ratio by 3/4; for each chosen j the congruence has an odd residue class
of positive u. This is an unbounded guarded clause, not all-input coverage.

## An infinite failure family for maximal immediate contraction

Set h=192k+7 and u=1. Since 3^64=1 modulo 256 and 3^8=161 modulo
256, v2(3^(h+1)-33)=7. Therefore s=1, and

    M_1=(3^(h+2)+29)/128,
    128*(M_1-x)=3^(h+2)-2^(h+7)+285>0.

The exponential difference is already positive at h=7 and its ratio
increases with h. Also 2^h-1=1 modulo 9, so the two basic original
predecessor guards do not immediately remove the upper member of this
family. At h=7 the first minimum is 205 and the maximally contracted
minimum is 154, both above the original entry 126.

The exact replay checks the native clause on 640 small parameter pairs,
38 guarded decreasing inputs and nine samples of this infinite family.
The displayed algebra proves the unbounded claims. The words fail native
replay under both 3x-1 and 5x+1 at the first failure fixture. No assertion
that all controls or all Collatz pairs admit the supplier follows.

The [[research/models_computation/exact_invariants_and_burst_ranks/source_elimination/guarded_mergers/_index|adjacent-confluence consumer explains why a true unchanged-entry decrease would suffice and why this guarded clause does not supply every pair]].
