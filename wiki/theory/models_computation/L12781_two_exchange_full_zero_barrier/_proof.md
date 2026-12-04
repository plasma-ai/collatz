---
name: theory/models_computation/L12781_two_exchange_full_zero_barrier/_proof
title: "Proof of L12781"
desc: "Simultaneous rotation of two full zeros bounds the two-exchange numerator difference."
tags: []
sources: []
created: 2026-10-29T19:30:00Z
updated: 2026-10-29T19:30:00Z
---

# Proof of L12781

***

Use the notation of
[[theory/models_computation/L12781_two_exchange_full_zero_barrier/_index|L12781]].
The modulus m divides D_r=2^(rp)-3^(rk), so it is coprime to six.
For a word W with first bit e and left rotation RW,

    2S_(RW)=3^e S_W+eD_r.                              (1)

Thus a full zero modulo m remains a full zero after any rotation.
Assume both w^r and a distinct output are full zeros and rotate both
to the same cut. This use of two zero conditions is indispensable.

A single unequal adjacent exchange has numerator difference a signed
unit monomial in two and three, so cannot preserve zero. For two
disjoint exchanges, cut at one pair and take the shorter cyclic distance
g to the second pair. Then 0<g<=rp/2. The number b of source ones
between the pair beginnings is at most ceil(r/2)k, and at most k if
r=2. Each pair has one one, so their exchanges preserve suffix counts
outside those pairs. After dividing an invertible monomial, their
numerator difference is

    +/-3^b +/-2^g.                                     (2)

This is nonzero: equality of the two positive powers would force g=0.
Its absolute value is at most Q^ceil(r/2)+A^ceil(r/2), or Q+A when
r=2. It therefore cannot be zero modulo the guarded m.

Two legal exchanges at the same pair undo each other. Two overlapping
nontrivial exchanges take 100 to 001 or 110 to 011, up to reversal and
rotation. Their differences, after removing a unit monomial, are 3 and
5. The guard excludes these as well. This covers every output in the
statement, including pairs crossing the displayed word boundary.

For the unit-source consequence, D|S_w implies

    S_(w^r)=((Q^r-A^r)/D)*S_w,

so D_r divides the input numerator. D>1 is odd, hence D>=3. For r=2,
D_r=D(Q+A)>Q+A. For r>=3,

    D_r=D*sum_(j=0..r-1)Q^(r-1-j)A^j
        >=3Q^(r-1)>Q^ceil(r/2)+A^ceil(r/2).

The guarded result applies.

## Why a difference-only version is false

Take w=01011 and r=2. Starting with 0101101011, exchange the cyclic
pairs beginning at positions 4 and 9. The output is 1101011010. The
numerators are 3422 and 1357, and their difference is -2065=-7*295,
where D_r=295. Neither numerator is zero modulo 295. Rotating a
congruence between two numerators alone is invalid across a cut where
their bits differ; (1) rotates actual zeros. This is where the whole
unit-source integrality contributes to the theorem.

General factor exchanges have nonunit Wronskians and are outside the
theorem. More than two letter exchanges are also outside it. The result
is a scoped obstruction to a supplier, not a cycle-exclusion theorem.
