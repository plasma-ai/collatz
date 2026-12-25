---
name: theory/g0_cycles/L15019_mixed_christoffel_words
desc: |
  Mixed lower or mixed upper Christoffel words with slopes
  on one side of log base three of two cannot give an integer
  return. The denominator grows at least as two to half the
  longest length divided by a fixed power of that length.
tags: []
sources: []
id: L15019
statement: |
  Let T(2x)=x and T(2x+1)=3x+2 on integers. Take a word w
  obtained by concatenating lower Christoffel blocks with at
  least two distinct slopes, all strictly below log_3 2 or all
  strictly above it. The block of slope k/l has successive
  prefix counts floor(j k/l), 0<=j<=l, with gcd(k,l)=1 and
  0<=k<=l. Alternatively use ceilings in all blocks. Let L be
  the largest block length, r=floor((L-1)/2), m the weight of w
  and q the reduced denominator of N(w)/(2^|w|-3^m), where
  N(w)=sum_(i:w_i=1) 2^i 3^(number of later ones) starting at i=0.
  Then q>=5 and q>=2^(r/2)/(sqrt(14) L). With the bound
  |j-h log_3 2|>=c |h|^-4.12 for integers h!=0 and j, with c>0
  absolute as proved in the paper, q>>2^r/L^5.12. No rotation of
  w is an integer cycle word, including over several laps, for
  T or x -> -T(-x). [map: signed shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-24T16:36:45Z
updated: 2026-12-24T16:36:45Z
---

# theory/g0_cycles/L15019_mixed_christoffel_words

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L15019_mixed_christoffel_words/_proof|_proof]]: An error across a join comes from just one end. A forced
rise or fall excludes an integral return. The contraction
at each boundary bounds the height of the rational cycle.

***

**A product may use arbitrarily many distinct slopes. The
restriction is that all lie on one side of $\log_3 2$ and all
round in the same direction.**

## Statement

Let $T$ halve even integers and send odd $x$ to $(3x+1)/2$.
Use the same formula on rationals with odd denominator. For
$0\le k\le l$ coprime, the lower block of slope $k/l$ has
prefix counts $\lfloor jk/l\rfloor$ for $0\le j\le l$.
The upper block uses ceilings. Concatenate any finite list of
lower blocks, or any list of upper blocks. Suppose at least two
slopes occur and all are below $\lambda=\log_3 2$ or all above it.

Write $L$ for the greatest block length and $r=\lfloor(L-1)/2\rfloor$.
The unique rational return with this parity word has reduced
denominator $q$ satisfying
$$
 q\ge5,\qquad q\ge\frac{2^{r/2}}{\sqrt{14}\,L},\qquad
 q\gg\frac{2^r}{L^{5.12}}.
$$
In the last bound we use $|j-h\lambda|\gg |h|^{-4.12}$.
There is no integral return for $T$ or for $x\mapsto-T(-x)$
at any rotation, including a return after several laps.

## Scope and attribution

[[../library/subbarao_2026_same_side_christoffel_words/theorem_1_1|Subbarao, Theorem 1.1]]
proves the exclusion. His
[[../library/subbarao_2026_same_side_christoffel_words/theorem_6_1|Theorem 6.1]]
gives the elementary quantitative estimate for lower blocks.
We extend that estimate to upper blocks and combine the height
argument with the estimate for two logarithms in
`paper/parts/p05_non_reaching_orbits/rising_blocks.tex`,
`lem_irrationality_log3_2`. It is the same input as in
[[theory/g2_divergence/L14152_segment_length_from_disjoint_rising_blocks/_index|the estimate for disjoint rises]].
No irrationality estimate is needed for the integer exclusion.

For two Farey neighbors
[[theory/g0_cycles/L14154_denominator_of_mixed_farey_blocks/_index|the determinant argument]]
gives a bound in terms of both parent denominators.
The product $01$ of blocks $0,1$ crosses the critical slope and
returns at $2$. Primitivity also matters. Treating $(001)^m$ as
one long block, then adjoining $0$ and $01$, would count an
unbounded length for a fixed rational orbit.

## Standing

Proved, tier 0. The proof derives the signed crossing argument
and both height estimates. See `lem_rising_cycles` in
`rising_blocks.tex` and `cycles_mixed_tiles` and
`cycles_longest_tile` in `cycles.tex` in the same directory.
The [[problems/collatz/no_nontrivial_cycles/claims/2026_12_24_subbarao|outside claim]] records the scope of
the technical report.

## How to verify

Check the negative case at the largest magnitude. Compare the
two counts at both ends of a join. Check the small table with
`paper/checks/elementary_checks.py`. For a rational return check
divisibility at the entry in the direction of contraction.

## Roadmap

The exclusion is complete for these words. General cycles need
not have such a decomposition.
