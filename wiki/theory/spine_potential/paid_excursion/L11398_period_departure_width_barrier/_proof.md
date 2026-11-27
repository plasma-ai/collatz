---
name: theory/spine_potential/paid_excursion/L11398_period_departure_width_barrier/_proof
title: "L11398: Proof"
desc: "A first departure supplies an integral inverse, but native repetition prevents its width from meeting the weighted price criterion."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# L11398: Proof

***

Let V_0 have column j equal to the difference of the coordinate vectors
at j+r and j, for 0<=j<h. The entries of Delta=A V_0 are
 a_(i+j+r)-a_(i+j). They vanish before the reverse diagonal and equal
delta in {-1,1} on it. Therefore det Delta=+/-1 and
B=V_0 Delta^(-1) is an integer right inverse.

Reversing Delta's columns gives a lower triangular Toeplitz matrix with
diagonal delta and other entries in {-1,0,1}. Its inverse subdiagonals
s_l satisfy |s_0|=1 and |s_l|<=sum_(j<l)|s_j|<=2^(l-1) for l>=1.
The l-th inverse row has absolute sum at most 2^l. Since every column of
V_0 has absolute sum two, G<=1+2 sum_(l<h)2^l=2^(h+1)-1.
For the weighted norm, the two nonzero positions j and j+r contribute
(1+beta^r)beta^(h-1-j). After reversal the bound is therefore
(1+beta^r)sum_(l<h)(2beta)^l, as stated.

For the width, the length-(h-1) carry factors at positions 1 and r+1
agree. Subtract their complete recurrence identities. Coprimality gives
q^(h-1) dividing Z_(r+1)-Z_1. Positivity and p/q>1 make this difference
strictly positive, while the original-source envelope gives

    q^(h-1)<=Z_(r+1)-Z_1<(Z_0+1)(p/q)^(r+1).

Multiply by q beta^(r+h). Since K=r+h, this is
q^h beta^K<q(p/q)(Z_0+1)beta^h. The right side tends to zero at a
fixed original. With Lambda>=1, the logarithmic margin of L11396 is at
most log(q(p/q)(Z_0+1))-h log(p/q), tending to minus infinity.

A complementary-factor control also retains the original. If length-l
factors at i<j are complementary, their summed recurrences give

    q^l(Z_(i+l)+Z_(j+l)+1)=p^l(Z_i+Z_j+1).

Thus q^l divides the positive integer Z_i+Z_j+1, and the same envelope
Z_s<=(Z_0+1)(p/q)^s-1 gives
q^l<=Z_i+Z_j+1<2(Z_0+1)(p/q)^j. The constant one uses the normalization
c=p-q. No source is replaced by a reflected negative orbit, and no
occurrence of such factors is forced by this calculation.
