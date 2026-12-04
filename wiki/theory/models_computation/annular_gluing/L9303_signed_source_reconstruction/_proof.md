---
name: theory/models_computation/annular_gluing/L9303_signed_source_reconstruction/_proof
title: "Proof of signed source reconstruction"
desc: "A coefficient-cleared dividend, even-integer rounding, and the exact converse identify the remaining source exclusion."
tags: []
sources: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T12:00:00Z
---

# Proof of signed source reconstruction

***

## The integer dividend

Because d>0 and Y>5, the condition |a|<M gives dY-a>-M.
The excluded-source condition implies dY-a is nonzero. A nonzero multiple
of M strictly greater than -M must be at least M. Hence

\[
dY-a\ge M,\qquad Y\ge(M+a)/d.
\]

Neither a real nonvanishing statement alone nor a large modulus alone is
enough: the coefficient bound controls the sign, and the actual integer
source supplies divisibility. If d is odd, any nonintegral rational a/d
satisfies the source exclusion. Even d gives the same arithmetic implication
without asserting that a/d follows a native rational itinerary.

## Equivalence with the height box

Fix h>=1, k=2^h, M=2k^3 and H=2k^2. Suppose a,d lie in the stated box
and satisfy the excluded-source condition. Since H<M, the preceding result
gives Y>=(M-H)/H=k-1. Both Y and k are even, so Y>=k.

Conversely, assume Y is the least even representative greater than 5 and
Y>=k. If Y<=H, choose

\[
d=\lceil M/Y\rceil,\qquad a=dY-M.
\]

Then 1<=d<=H and 0<=a<Y<=H, with dividend M. If d=1, minimality gives
Y<=M+4 and hence a<=4. If d>1 and a/d is an integer, it differs from Y
by M/d strictly between 0 and M, and is not in Y's residue class.
This proves the excluded-source condition in both cases.

If Y>H, take the H+1 residues iY modulo M for 0<=i<=H and partition
[0,M) into H half-open intervals of length M/H=k. Two residues in the
same interval give integers 1<=d<=H and q with |dY-qM|<=k. Put
a=dY-qM. Since dY>H>=k, q is positive. Also |a/d|<=k<Y, so a/d
cannot be an even integer greater than 5 in the residue class: Y was its
least such member. This supplies the required vector.

Thus the short-vector supplier is exactly equivalent to the source clock
on each residue class. It is not a separately obtained weaker theorem.

## The zero direction is a genuine obstruction

For the actual mixed word gf at p=71, h=3, M=1024, the vector
(a,d)=(76,1) obeys |a|<M and congruence but has dividend zero.
Omitting source exclusion would give the false inequality 76>=1100.
The vector (-36,13) instead has dividend 1024 and yields lower bound 76.

More generally take the even residue R=6 and h>=3. Every vector in the
height box obeys

\[
-M<6d-a\le7H<M.
\]

Congruence therefore forces a=6d. Every short vector lies on the zero
direction, so no vector satisfies the source exclusion. This is an
obstruction for general lattices, not a claim that residue 6 is realized
by a mixed word. The sparse-word arithmetic must do additional work.

## Controls and scope

The proof uses the ordinary positive integer Y, not a 2-adic source or a
positive rational of small height. It is a separation lemma, not a clock
for every integer orbit. A native cycle can provide exactly the excluded
zero dividend. Consequently the implication does not pay unbounded laps
of the 3n-1 or 5n+1 control cycles.
