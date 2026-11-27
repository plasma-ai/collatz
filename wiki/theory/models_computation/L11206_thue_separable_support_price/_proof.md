---
name: theory/models_computation/L11206_thue_separable_support_price/_proof
title: "Proof: The support price of an exactly separated Thue twist"
desc: "Exact separation forces quadratic support width; bounded exceptional-row repairs and the specified common-denominator certificate fail."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-31T21:28:12Z
---

# Proof: The support price of an exactly separated Thue twist

***

The full-spark property of L13280 requires |Sigma|>=n+1. Dividing the
separation equations by their t=0 equations shows that, for each t<n,
E_(J+t+j)-E_(J+j) is independent of j in Sigma. Taking consecutive
differences, all length-(n-1) Thue words starting at J+j+1 agree.

Here is the needed overlap-free fact without an external premise.
The Thue word has no triple of equal symbols, because every length-three
factor contains an aligned complementary pair. It has no alternating
factor of length five: desubstitution at either starting parity would
give a triple of equal symbols. In an overlap of odd period p, every
adjacent pair has a copy shifted by p; one copy is aligned. Thus the
overlap must be alternating, impossible for p>=3. Period p=1 gives
a triple of equal symbols. An even-period overlap, restricted to indices
of its starting parity, descends to an overlap of half the period in
Thue or its complement. Repeating reaches the excluded odd case.

Two equal length-L factors starting p<L apart have a union of period p
and length L+p>=2p+1, an overlap. Therefore distinct support indices
are at least n-1 apart, and n+1 indices have width at least n(n-1).
This exceeds ceil(5n/3) for every n>=3.

For the specified common-denominator price, use k/2<=E_k<=(k+2)/2.
At d>=n(n-1), the exact formulas yield

```text
nu <= 5J^2+(10n+67/2)J+10n^2+(135/2)n+1,
D3 >= 4J^2+(37/2)J+(45/2)n^2-45n-1/2.
```

For n>=23 this lower bound for D3 is positive. The exact inequality
3^125>2^198 allows log2(3) to be replaced by 198/125 in the upper
bound for nu+11-D3 log2(3). Maximizing its concave quadratic in J
over all real J gives

```text
P(n)=-(28922/4175)n^2+(644969/4175)n+5372929/334000,
P(23)=-31863151/334000,
P'(23)=-685443/4175, P''<0.
```

Thus P(n)<0 for all n>=23, without an omitted shift range. A nonzero
integral vector has weighted sup norm at least one, since q<1 and all
weights are at least one. The common-denominator sufficient certificate
therefore cannot pay even before charging the positive original. This
argument grants no uncomputed individual pair-content refund and does
not rule out a construction using such a refund.

Finally suppose rows in R are deleted. Since |Sigma|>=n+1 and d<2n,
two support indices are adjacent, j and j+1. On every remaining row
t the ratio of their twists is r^epsilon_(J+t+j+1), which must be
constant. Every length-n Thue factor contains at least floor((n-1)/2)
occurrences of each symbol: discard at most two endpoint symbols and
partition the remaining word into aligned complementary pairs.
At least that many rows must be deleted. Many exceptional entries
might still have a structured low-rank correction; no such rank lower
bound has been proved.
