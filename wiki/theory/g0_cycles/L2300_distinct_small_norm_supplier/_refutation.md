---
name: theory/g0_cycles/L2300_distinct_small_norm_supplier/_refutation
desc: "Two near-critical rational cycles with every member of norm at least one and two smallest distinct norms summing above six."
tags: []
sources: []
created: 2026-10-27T03:30:00Z
updated: 2026-10-27T03:30:00Z
---

# theory/g0_cycles/L2300_distinct_small_norm_supplier/_refutation

***

The claim being refuted is
[[theory/g0_cycles/L2300_distinct_small_norm_supplier/_index|L2300]]. A
counterexample defeats the statement itself.

## The two cycles

Both words are held in `evidence/assets/refuting_words.json` as
exponent runs. A word (a_0,...,a_305) determines the unique rational
solution of x_(i+1)=(3x_i+1)/2^(a_i), indices modulo 306, namely
x_0=C/(2^485-3^306) with C the usual cycle numerator. The replay
checks that each exponent is literally v_2(3x_i+1), that the orbit
closes, that the 306 states and their annular placements are distinct
and that no proper rotation of the word equals it. All states are
positive odd localized rationals with one common denominator d prime to
six; d has 476 bits.

W3 differs from W2 of
[[theory/g0_cycles/L2289_global_lowbit_selector/_index|L2289]] at 23
positions and W4 differs from W1 at 54; both were reached by adjacent
swaps and unit transfers that preserve K and the exponent total. W3 has
234 ones, 30 twos and 42 larger exponents, with minimum about 1589.66.
W4 has 236 ones, 29 twos and 41 larger exponents, with minimum about
1742.21.

On both words all 46665 pair differences and all 4728720 canonical
annular triangles are nonzero with stripped numerator at least d, so
every member has norm at least one and the first alternative fails. On
W3 the distinct norms below 8 are exactly four:

| norm, about | member | labels in increasing u order | coefficients |
| --- | --- | --- | --- |
| 2.621808 | pair | (4,5) | (1,-1) |
| 4.031095 | triangle | (2,6,10) | (3,-7,4) |
| 4.185440 | triangle | (12,7,1) | (-8,9,-1) |
| 7.395661 | triangle | (7,1,5) | (4,3,-7) |

The two smallest sum to about 6.652903, so no two members of different
norms have norm sum below six and the second alternative fails. On W4
there are eight distinct norms below 8; the two smallest are about
2.873208, at the pair (3,4), and 3.127441, at the triangle (13,8,5) with
coefficients (-4,5,-1), with sum about 6.000649. The decimals describe
the exact comparisons the replay makes; they are not inputs. The words
were found by a local search on a penalty over distinct small norms; the
search is not evidence, and the replay checks the final words from
scratch.

## Why so few distinct norms

Many members share each norm, because norms are conserved along shared
exponents. If z=sum c_m x_(i_m) has sum c_m=0 and every position i_m
has the same exponent a, then sum c_m x_(i_m+1)=(3/2^a)z, so the
shifted combination has the same two-prime norm. For a canonical
triangle the same holds when the three positions share both the
exponent and the annular normalization, since then the lowbit terms
cancel, the lowbits scale by one common power of two, and the primitive
canonical vector is unchanged up to sign. On W3 the 1226 original
members of norm below 8 fall into four norm classes. The replay checks
the pair form on every pair of W3 positions with equal exponents. The
condition "two different norms" therefore asks for two classes, which a
word can make scarce.

## What survives

On both words the
[[theory/g0_cycles/L2298_two_register_unit_descent/_index|unit combination]]
of the two smallest members is the actual nonzero value uz(A+eps B)/d,
where A and B are the stripped numerators. Its norm is about 0.117441
on W3 and about 0.004708 on W4, below one, while the size bound
(A+B)/(6d) is about 1.108817 and 1.000108. A and B are coprime, so
two-register descent ends at norm 1/d. The witnesses therefore refute
the size inequality only.

A different size condition survives. If two original values have distinct
norms A/d and B/d with |A-B|<2d, write their signed numerators as
plus or minus uA and plus or minus zB, where u and z are positive
2,3-units. The signed unit difference is the actual coefficient
combination of value uz(A-B)/d. Since A and B are odd and unequal,

$$
 0<N\bigl(uz(A-B)/d\bigr)
   \le \frac{|A-B|}{2d}<1.
$$

For W3 and W4 the two smallest distinct norms differ by about
1.409287262 and 0.254233517, respectively. The replay checks both
strict comparisons and the resulting nonzero combinations exactly.
This repairs the sufficient test on these words without requiring
their norms to have small sum. It does not prove that every literal
source has two original norms this close.

The same repair passes explicit W1/W2 tests. On W1 use the odd pair
(0,10) and canonical triangle (7,11,6), with coefficients (-7,4,3).
Their norms are about 25.956145 and 25.966426, less than 1/50 apart.
On W2 use the canonical triangles (0,6,8), coefficients (1,-7,6),
and (4,6,1), coefficients (-3,2,1). Their norms are about 3.166482
and 3.208837, less than 1/20 apart. These members are specific
witnesses; no minimum-gap assertion is made. The W1 example also
shows why a cutoff at norm 8 cannot capture every close-norm certificate.
The full original families on the integer controls have every distinct
norm gap at least two; 3x-1 through 17 attains equality. Thus strictness
at the gap-two boundary is necessary.

The bounded shared-anchor pair-plus-triangle enlargement also survives
both words. In annular coordinates W3 has

$$
 C_3=3(e_0-e_2)-(e_2-2e_3+e_5)
     =3e_0-4e_2+2e_3-e_5,
$$

where all four literal heights are 107. Its norm is about 0.971444,
strictly below 49/50. W4 has

$$
 C_4=3(e_1-e_2)-2(-8e_9+15e_4-7e_1)
     =17e_1-3e_2-30e_4+16e_9,
$$

of norm about 0.0746051, strictly below 3/40. The heights at
(1,2,4,9) are (70,70,69,66). Both vectors are primitive, satisfy
sum(c_i)=sum(c_i*2^(t_i))=0, and have nonzero values. The pair and
canonical triangle share one label, and both multipliers have magnitude
at most three. These are existence witnesses, not minima or a uniform
selection theorem. They are replayed by this claim's evidence.

Each successor below is implied by the preceding condition, starting
with L2300, cycle by cycle. The first two explicitly retain L2300's
single-member alternative:

1. one strict original member, or two members of different norms whose
   actual unit combination has norm below one;
2. one strict original member, or two members generating a Z[1/6]
   ideal of norm below one;
3. the whole zero-sum module has norm below one, that is Q<d with
   Q=strip23(gcd(n_i-n_j)), since the pair differences generate it.

Each implies the integer target, and the third, for every positive
rational cycle with minimum above one, is the target together with the
absence of immune rational cycles, as
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/immunity|the immunity page]]
shows. No uniform proof of these successors is supplied. Their failure
on an integer cycle is integrality itself.

The integer controls (3x-1 through 5 and 17, 5x+1 through 13 and 17)
satisfy none of the three, as they must, since every member norm on an
integer cycle is an integer.
