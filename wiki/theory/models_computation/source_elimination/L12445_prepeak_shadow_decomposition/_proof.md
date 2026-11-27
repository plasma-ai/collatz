---
name: theory/models_computation/source_elimination/L12445_prepeak_shadow_decomposition/_proof
title: "Pre-peak inverse words and the negative-cycle shadow: argument"
desc: "An ordinary negative-cycle shadow describes the inverse tree through its A-th odd division; the complete first-trit exclusion retains its clock range."
tags: []
sources: []
created: 2026-10-29T22:55:00Z
updated: 2026-10-29T22:55:00Z
---

# Pre-peak inverse words and the negative-cycle shadow: argument

***

The actual packet prefix and R<2^N are supplied by
[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_proof|L12433]].
In shifted coordinates H=x+1, inverse E(H)=2H-1 and O(H)=2H/3 retain
every full integer division.

## Ordinary negative shadow

An inverse word of length l with b<=A odd divisions from 3^A-9 has endpoint

    3^(A-b)*2^l+1-u.

Here -u is the physical endpoint of the same word from -10. Before each of
the first A divisions, the positive homogeneous term is divisible by 3;
native admission is exactly native shadow admission, including the A-th O.
Thus u is a positive ordinary integer whose forward 3x-1 orbit reaches 10.

For its first-arrival counts l0,b0 put F=3b0/2-l0. Extra laps around
5 -> 7 -> 10 -> 5 add three letters and two odds, leaving F unchanged.
An even step has logarithmic ratio -1. An odd step at u>=7 has ratio at
least 1/2, since (3u-1)/(2u)>=10/7>sqrt(2). The only smaller odd basin
value is 5, with deficit delta=1/2-log2(7/5), and a first-arrival path
passes it at most once. Therefore

    F<=log2(10/u)+delta*[the path passes 5],
    u<=(50*sqrt(2)/7)*2^(-F)<(1011/100)*2^(-F).

The last comparison follows by squaring rational quantities. Since u>=5
and F is a half-integer, F<=1, with equality only at u=5. For u>=6
the preceding bound is strictly less than 1. For b<A,

    H>=2^(3A/2-F)+1-u
      >2^(-F)*(2^(N+3)-1011/100)+1>2^N>R.

This controls the additive shadow uniformly even when F is very negative.
If b reaches A, its prefix through the A-th O ends at
H'_u=2^(N+3-F)+1-u. Its last shadow letter is O, so u is odd;
b0 is even, b0<=A, and F is an integer. Conversely append (A-b0)/2
cycle laps to the forward shadow path and reverse it. This realizes the
claimed prefix with its final O exactly the A-th one. The cut u=5,F=1
is the source low cut; every other one has F<=0.

## Complete finite exclusion with its clock hypothesis

Suppose N+100<2^4095 and a first crossing from the peak uses at most
A+24 odd divisions. Before crossing, all inverse states are >=R>2.
Each E multiplies by at least 3/2, and each O by exactly 2/3. Since
the peak is greater than R, a crossing must have fewer E than O letters.
Its whole length is therefore less than 2(A+24)<2^4096; the actual
source clock N+36 is also below 2^4096. Hence
[[theory/models_computation/source_elimination/L12439_first_crossing_separation/_index|L12439's first-crossing inequality]]
applies and gives normalized homogeneous price lambda<=1.

For a suffix of length l' and b'<=24 divisions at a cut H'_u,

    lambda=2^(l'-33-F)*3^(23-b').

Since l'>=b', lambda>=2^(-9-F)/3. Thus F<=-11 cannot pay. The
shadow bound confines F>=-10 to odd u<=10352. Every such u is
completely followed to 10 or to a repeated different cycle; an exhausted
computation cap causes failure, not omission. Exactly 481 qualifying cuts
remain, with maximum u=9131 and every b0<A0.

The first 24 trits of every H'_u are independent of j because
2^(188286357654)=1 modulo 3^24. A complete integer-residue tree checks
their admitted suffixes. It prunes only if
lambda*(2/3)^(24-b')>=1; equality at this boundary is impossible by
unique prime factorization. The traversal visits 6331 nodes and finds
no admitted lambda<1 suffix. Its only lambda=1 case is u=5,F=1,
l'=34,b'=23, with exact additive remainder zero: it returns R.
This proves the stated finite-precision exclusion in its clock range.

## Supporting finite mass and the remaining gap

Using the conditioned weights from
[[theory/models_computation/source_elimination/L12438_conditioned_packet_measure/_index|L12438]],
the entry point also checks the 44 cuts F>=-6 through length 46, including
all omitted E tails. Their sum is exactly

    65811773128466422059529680120281156819 /
    257073640316928000000000000000000000000 < 0.25600359.

This is a supporting finite-cut homogeneous-price bound, not a proved bound
on the whole pre-peak forest. The infinite tail F<=-7 remains unbounded
here, and no fixed ordinary parameter is excluded by a measure estimate.
The first crossing can also use more than A+24 odd divisions or clocks
outside the hypothesis. No supplier over those choices is proved.

The ordinary shadow and native original are essential: rational shadows
need not obey u>=5 or the full divisibility guards. The 3x-1 cycles are
used only to describe that shadow, and the complete 3x-1 cycles through
5 and 17 and 5x+1 cycles through 13 and 17 remain cycles in the evidence.
