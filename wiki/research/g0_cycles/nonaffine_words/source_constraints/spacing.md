---
name: research/g0_cycles/nonaffine_words/source_constraints/spacing
desc: "A CRT separation witness and three exact rational escapes from all full pairwise 2,3-adic spacing inequalities."
tags: []
sources: []
created: 2026-10-28T23:34:10Z
updated: 2026-10-28T23:34:10Z
---

# research/g0_cycles/nonaffine_words/source_constraints/spacing

***

## Two-sided integer separation

### Two-sided lattice — proved; literal redundancy is false

Let r_ij be two phases' common forward binary prefix length, and b_ij
their number of equal immediately preceding exponent letters. The
common backward word gives

    2^B(x_i-x_j)=3^b(x_(i-b)-x_(j-b)).

On ordinary integers, 3^b divides x_i-x_j. Therefore the coprime
factors combine:

    2^r_ij * 3^b_ij | (x_i-x_j).

The product can give an obstruction when neither factor does. For

    w=(1,1,1,1,2,1,1,5), (K,A)=(8,13), q=1631,

the normalized diameter is 66282/1631, between 27 and 54. Every
forward modulus is <=16 and backward common-word modulus <=27, but
phases 4 and 3 have combined modulus 54. Every nearest phase gap is
also >2. Thus the two separate tests pass while their CRT combination
excludes unit admission. This refutes literal finite redundancy of the two-sided test;
it is not an integer cycle or a proof of generic coverage.

### Full pairwise 2,3-adic repair — tested; generic coverage still missing

The exact 3-adic valuation of a phase difference can exceed the common
backward-word length. The stronger necessary condition is

    |x_i-x_j| >= 2^v2(x_i-x_j) * 3^v3(x_i-x_j)

for every pair. The shared checker tests this stronger predicate on the following
exact rational controls:

| (K,A) | Unit minimum | Unit maximum | Smallest gap | All full pair tests |
|---|---:|---:|---:|---|
| (41,65) | 164.250 | 30596.374 | 23.701 | pass |
| (94,149) | 325.763 | 863847.604 | 27.194 | pass |
| (306,485) | 2990.581 | 5412572783.639 | 267.768 | pass |

The decimals only summarize exact integer acceptance comparisons. All
words are primitive, have coprime counts, letters in {1,2,3}, and q>1.
The 41-letter word is

    21111111122222111221231331132223111122111.

All complete words are in `evidence/assets/spacing_words.json`. Thus combined spacing
has a genuine gain, but even all full pairwise inequalities do not force
ordinary membership or a smaller target. An argument also consuming
D(w)|C(w) may separate these controls; that missing arithmetic input
has not been proved unnecessary.


These are necessary conditions on an already admitted ordinary source.
The binary and ternary valuations are those of the rational differences
(the full determinants here are coprime to 6). A small normalized rational
gap may violate an integer lattice bound; after scaling by the full native
denominator, the corresponding integer cycle remains valid. The full
pairwise tests do not assert conductor cancellation. The
[[theory/g0_cycles/L2824_balanced_state_exclusion/_index|balanced-family
exclusion]] supplies a separate complexity and spread argument; an average
clock cannot replace a uniform window bound. For example (1^12,2,3,7)
has mean 24/15 but five-letter windows of clock 5.
