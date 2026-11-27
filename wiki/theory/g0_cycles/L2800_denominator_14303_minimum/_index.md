---
name: theory/g0_cycles/L2800_denominator_14303_minimum
desc: "A complete exponent reduction and necklace census exclude every lower-rank positive unit cycle with exact denominator 14303."
tags: []
sources: []
id: L2800
statement: |
  For the positive rational unit-forcing 3x+1 cycle with primitive odd
  word (2,2,1,3,1,1,2,2,1,1,3,1,1,2,1,2,1), the common reduced denominator
  is 14303 and the maximum is 3618751/14303. No positive rational odd
  3x+1 cycle with this exact reduced denominator has smaller lexicographic
  rank (primitive odd period, maximum). In fact any such cycle of period
  at most seventeen must have counts (17,27), and the stated source has
  least maximum among all cycles in that denominator class.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:23:55Z
updated: 2026-10-27T18:30:11Z
---

# theory/g0_cycles/L2800_denominator_14303_minimum

[[theory/g0_cycles/_index|..]]

***

## Proof

Every positive phase with exact denominator b=14303 is at least 1/b.
For any primitive target with k<=17 and total exponent a,

    2^a=product_j(3+1/Y_j)<2^(14k),

because 3+b=14306<2^14. Thus a<14k. Literal closure implies
b divides 2^a-3^k and positivity implies 2^a>3^k. The exact modular
check over all k<=17 and a<14k leaves only (17,27).

Since gcd(17,27)=1, every cyclic composition of these counts has a
unique rotation whose prefix sums S_j satisfy 17 S_j>=27j. To see
uniqueness, the centered heights 17 S_j-27j at j=0,...,16 are distinct;
rotate at their unique minimum. This enumerates every necklace once.

The [[research/g0_cycles/nonaffine_words/quotient_images/evidence/_index|complete exact enumeration]]
checks 312455 such words, of which 843 have reduced denominator 14303.
For each word compute C=sum_j 3^(16-j)2^S_j and D=2^27-3^17,
retain D/gcd(D,C)=14303, and compute every rotated literal numerator.
Their least maximum is 3618751/14303, attained by the stated word.
The exponent bound accounts for every possible total, not a chosen window.

**Standing.** Author-recorded reduction and finite exact evidence, tier 0.
The result fixes the exact denominator; it does not concern denominators
14303^v with v>1 or multipliers that cancel 14303.

## Roadmap

The exact-denominator minimum is proved. It supplies a control for
[[research/g0_cycles/nonaffine_words/quotient_images/_index|ordinary versus rational coverage of changed-count quotient images]],
not an obstruction to every integer-preserving non-affine operation.
