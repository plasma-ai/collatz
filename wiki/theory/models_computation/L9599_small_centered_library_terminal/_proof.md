---
name: theory/models_computation/L9599_small_centered_library_terminal/_proof
title: "Proof of L9599"
desc: "The complete atomic pair lists have contracting slopes; source congruences and the maximum fixed points leave only the unit label one."
created: 2026-10-28T15:45:00Z
updated: 2026-10-28T15:45:00Z
---

# Proof of L9599

At fixed length and odd count the numerator determines a word uniquely:
its first bit is numerator parity, and removal of that bit gives the
decoding recurrence described below. Put e(u)=S(u)+3^k-2^L. The partner
condition is e(u)=2^m e(v). Enumerate all words of each length 1 through
8 and group them by odd count and e. This finds every pair. Removing
those that decompose into shorter pairs leaves exactly:

| m | Source u | Target v |
| ---: | --- | --- |
| 1 | 10 | 10 |
| 1 | 11000 | 01010 |
| 1 | 1101000 | 0110010 |
| 1 | 11001000 | 01001010 |
| 1 | 11011000 | 01111000 |
| 1 | 11100000 | 00110010 |
| 2 | 10 | 10 |
| 2 | 100 | 001 |
| 2 | 10001 | 01001 |
| 2 | 1000101 | 0101001 |
| 2 | 1011001 | 1110100 |
| 2 | 1011010 | 1111000 |
| 2 | 10011000 | 00011010 |
| 2 | 10110001 | 11100001 |
| 2 | 10111000 | 11001010 |
| 3 | 10 | 10 |
| 3 | 1011000 | 0011010 |

The finite exhaustiveness check is retained as executable evidence.
For an even numerator remove a zero and divide by 2. For an odd
numerator with k remaining ones, remove a one and replace the numerator
by (S-3^(k-1))/2, reducing k. Negative remainder or an extra one is
impossible. Ending with remainder and remaining count both zero is
necessary and sufficient. This also checks uniqueness of each entry.
Induction on length proves that every pair decomposes into the listed
atoms: a non-atomic pair is removed only when shorter accepted pairs
give its entire source and target.

Every listed source and target block is an increasing affine contraction.
In a cyclic sequence of such maps every anchor is at most the largest
block fixed point. Indeed take a largest anchor X and its incoming
map of slope t<1 with fixed point f. Its preceding anchor Z<=X gives
X=tZ+(1-t)f<=tX+(1-t)f, hence X<=f.

The exact largest fixed points are

| m | Source maximum fixed point | Target maximum fixed point |
| ---: | --- | --- |
| 1 | 1 | 1 |
| 2 | 151/47 | 73/47 |
| 3 | 1 | 1 |

For a native source concatenation, composition gives
2^m S(v)=S(w)+(2^m-1)D. Since D is odd and D divides S(w), it also
divides S(v). The target fixed anchor Y is integral, and
X=1+2^m(Y-1). At every refined atomic source cut, therefore,
X is congruent to 1 modulo 2^m. Each displayed source fixed-point
bound is smaller than 1+2^m. A positive integral cut can only be 1,
which lies on the terminal cycle. For a native concatenation of the
target words, the target fixed-point bounds are all below 2, so a
positive integral cut is again 1, without needing the inverse map.

As a second check, each atom has 4L>=7k. Thus any such concatenation
has p/k>=7/4. A nonterminal unit cycle has odd phases at least 3,
so 2^p=product(3+1/x_j)<=(10/3)^k, contradicting
2^(7/4)>10/3; the latter inequality is exactly 128>10000/81 after
raising to the fourth power. Both arguments apply to arbitrary
concatenation length. Neither bounds a longer centered library.
