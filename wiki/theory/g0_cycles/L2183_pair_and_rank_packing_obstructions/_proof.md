---
name: theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/_proof
desc: >-
  Derives the necessary integer two-prime test and specifies complete finite
  checks for the pairwise and twelve-rank counterexamples and their repairs.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2183_pair_and_rank_packing_obstructions/_proof

***

## Integer condition and exact reconstruction

For a nonzero ordinary integer z, core(z)>=1. If q is coprime to six,
the normalized two-prime size of z/q is core(z)/q, also when z and q
have a common divisor. Thus an integer orbit cannot have a nonzero
integer-coefficient combination of its values with normalized size below
one. In unreduced numerator coordinates the condition is core(z)>=D.
Zeros impose no contradiction and are omitted explicitly.

For a positive word e, put S_j=sum_(i<j)e_i and

    N_0=sum_(j=0)^(K-1) 3^(K-1-j)2^S_j,
    D=2^E-3^K.

Successive exact divisions N_(i+1)=(3N_i+D)/2^(e_i) construct the
cycle; the final division is checked to return N_0. Distinct numerators
give the primitive cycle. Their positivity, oddness, minimum above D
and failure of integrality are all checked, without numerical rounding.
The multiplier is three and the normalized offset is literally one.

## Pair fixture

The first word has D=5077565 and numerators, in orbit order,

    710331971, 1068036739, 1604593891, 2409429619, 3616683211,
    5427563599, 8143884181, 6109182527, 9166312573, 6876003821,
    5158272257, 241873349, 182674403, 276550387, 417364363,
    628585327, 945416773.

Their common gcd with D is one. Removing two and three factors from
every one of the 136 pair differences gives minimum 5496433, attained
at positions 0 and 12. Hence every pair passes the necessary test.
The four-value difference at the stated positions is 12129340, whose
core is 3032335. Its normalized size is 606467/1015513<1. It is nonzero
and uses four distinct shared values, with two positive and two negative
coefficients.

## Rank-prefix fixture

The second literal word is the prefix_fixture input. The checker
reconstructs all 15601 numerators and their exact order. There are 78
unordered pairs with repetition from the twelve least ranks. Every
four-value expression on these ranks is a difference of two such pair
sums. Comparing every pair of distinct sums is therefore exhaustive,
including repeated ranks and exact zeros. Every nonzero comparison has
core at least D.

In the twenty-four least ranks, the retained difference is

    N_14619+N_14610-N_14556-N_14550.

The checker verifies the rank memberships, nonvanishing and core<D
directly. It retains the word rather than a decimal approximation of
the large rational values. This closes the stated finite proof, not a
claim about all words in its length-and-sum cell.

## Controls and limits

The necessary integer test preserves the trivial cycle, the positive
3x-1 cycles through 5 and 17, the 5x+1 cycles through 13 and 17 and
the offset-59 integer clearing. The evidence checks their actual rows
with their actual multiplier and offset and all four-value expressions
on their complete sets. No rational normalization is used when checking
these literal integer controls.

Passing a necessary pair or prefix test does not make a rational cycle
integral. Conversely, rejecting these examples by a stronger tuple
does not supply a tuple for every possible cycle. Neither result
provides the missing uniform recurrence or arithmetic supplier.
