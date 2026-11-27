---
name: theory/models_computation/sparse_transport/L5168_adjacent_pair_cone/_proof
title: "Proof: an integer cone for adjacent paired excursions"
desc: "A shifted integer cone makes the defect nonnegative at the first balanced return from an even adjacent pair."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:00:00Z
---

# Proof: an integer cone for adjacent paired excursions

***

The first step has h=-1 and Y=3X+2, with X,Y now denoting its outputs.
For h=-s<0 write D=Y-3^s X. The claimed invariant is D<=3^s-1,
which holds initially with s=1,D=2.

If a and b are the current parities of X and Y, respectively, then

\[
s'=s+b-a,\qquad
D'=\frac{3^bD+b-3^{s'}a}{2}.
\]

Thus EE gives D/2, OO gives (3D+1-3^s)/2, EO gives (3D+1)/2
at s'=s+1, and OE gives (D-3^(s-1))/2 at s'=s-1. The first
three preserve D'<=3^(s')-1 directly. In the last case the upper
bound is 3^(s-1)-1/2. Literal parity makes D' an integer, so
D'<=3^(s-1)-1. This includes s'=0, where D'=Y'-X'<=0.
An integer h with increments in {-1,0,1} cannot become positive
before returning to zero. This proves every stated time and the return
conclusion. Integrality at the last half-unit is the decisive step.

The result cannot be strengthened to a zero defect without more input.
The pair (1345210,1345211) first returns after 15 steps at
(269351,269347), defect 4. The pair (4346,4347) first returns after
65 steps at (4616,4306), defect 310. Each word in the second pair has
41 odd letters, and 3^41<2^65.

The native controls fail the sign conclusion: for 3x-1 the pair (4,5)
first returns at (1,5) after six steps; for 5x+1 the pair (2,3) first
returns at (3,4) after two steps. These checks use actual positive
integers in each control map. The lemma does not assert return existence,
rank payment or a norm estimate.
