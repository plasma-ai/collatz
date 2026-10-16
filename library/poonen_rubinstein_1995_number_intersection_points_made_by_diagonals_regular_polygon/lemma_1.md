---
name: poonen_rubinstein_1995_number_intersection_points_made_by_diagonals_regular_polygon/lemma_1
title: "Lemma 1 (p. 7): a minimal relation among k distinct roots of unity rotates into the p_1...p_s-th roots of unity with p_s <= k"
desc: |
  Poonen and Rubinstein's Lemma 1, a corollary of Mann's theorem: a minimal
  vanishing sum with positive integer coefficients of k distinct roots of
  unity can be rotated so that every root is a p_1 p_2 ... p_s-th root of
  unity for distinct primes p_1 < ... < p_s <= k.
created: 2026-10-08T16:58:15Z
updated: 2026-10-08T16:58:15Z
---

***

## Statement

Setting (p. 6). A relation is an equation
$\sum_{i=1}^k a_i\eta_i=0$, the paper's (4), with the $a_i$ positive
integers and the $\eta_i$ distinct roots of unity; its weight is
$w(S)=\sum_{i=1}^k a_i$. The relation is minimal when it has no nontrivial
subrelation: $\sum_i b_i\eta_i=0$ with $a_i\ge b_i\ge0$ forces $b_i=a_i$
for all $i$ or $b_i=0$ for all $i$. With $\zeta_n=\exp(2\pi i/n)$, $R_p$
is the relation $1+\zeta_p+\cdots+\zeta_p^{p-1}=0$ for a prime $p$, and a
rotation of a relation multiplies every term by one root of unity.

**Lemma 1** (p. 7, quoted). "If the relation (4) is minimal, then there are
distinct primes $p_1<p_2<\cdots<p_s\leq k$ so that each $\eta_i$ is a
$p_1p_2\cdots p_s$-th root of unity, after the relation has been suitably
rotated."

Here $k$ is the number of distinct roots in the relation, not its weight.

## Proof pointer

P. 8: the paper gives it as a corollary of Theorem 1 of its reference [8]
(H. Mann, On linear relations between roots of unity, Mathematika 12
(1965), 107--117), which is not read here.

## Read depth

Claims checked: the statement and the definitions it uses were read on the
page images of the print. Its proof is the cited theorem of Mann, which was
not read. Nothing here is independently reviewed.

## Dependencies

Mann's theorem (external). Used in [[poonen_rubinstein_1995_number_intersection_points_made_by_diagonals_regular_polygon/lemma_3|Lemma 3]] and
[[poonen_rubinstein_1995_number_intersection_points_made_by_diagonals_regular_polygon/theorem_3|Theorem 3]].

**Source.** Bjorn Poonen and Michael Rubinstein, The number of intersection
points made by the diagonals of a regular polygon, SIAM J. Discrete Math. 11
(1998), no. 1, 135--156; arXiv:math/9508209. Labels and pages are those of the
arXiv v3 text, the edition named on the
[[poonen_rubinstein_1995_number_intersection_points_made_by_diagonals_regular_polygon/_index|source card]].

## Bears on

[[../wiki/theory/g0_cycles/L238_wedge_census_pin/_index|L238's wedge census]],
as context only: the source card ties the classification to the
roots-of-unity count in L238's appendix.
