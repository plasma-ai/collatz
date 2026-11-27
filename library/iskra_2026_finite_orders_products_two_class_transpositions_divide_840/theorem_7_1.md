---
name: iskra_2026_finite_orders_products_two_class_transpositions_divide_840/theorem_7_1
title: "Theorem 7.1: finite orders of products of two class transpositions divide 840"
desc: |
  If the product ab of two class transpositions has finite order, that order
  divides 840 = lcm(1, …, 8); Example 7.2 reports order 840 for
  τ_{0(40),18(28)}·τ_{4(42),5(15)}. The answer the Kourovka Notebook cites
  for Kohl's 18.48. Claims checked; proof not verified; the example's order
  is Kohl's RCWA computation, not reproduced.
tags: []
sources: []
created: 2026-11-25T05:07:12Z
updated: 2026-11-25T14:39:13Z
---

# Theorem 7.1: finite orders of products of two class transpositions divide 840

[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/_index|Source digest]]

***

## Statement

Setting (Section 2, pages 2–3). For integers 0 ≤ r < m, r(m) is the residue
class {r + mk : k ∈ Z}; for disjoint classes r1(m1) and r2(m2) the class
transposition τ_{r1(m1),r2(m2)} interchanges r1 + km1 with r2 + km2 for every
integer k and fixes every other integer. The theorem concerns any two class
transpositions a and b; ord(ab) is the order of the permutation ab of Z.

**Theorem 7.1** (page 15). If ord(ab) is finite, then ord(ab) divides 840.

The proof argues that every cycle of ab then has length at most 8, and
840 = lcm(1, 2, …, 8). So, if the theorem is right, the finite orders of
products of two class transpositions lie among the 32 divisors of 840, and only
finitely many integers occur as such orders, the affirmative answer to Kohl's
question 18.48.

**Example 7.2** (pages 15–16). The product τ_{0(40),18(28)}·τ_{4(42),5(15)} has
order 840. Both are class transpositions, since gcd(40, 28) = 4 does not
divide 18 and gcd(42, 15) = 3 does not divide 1. The paper reports the order
as Kohl's computation with the GAP package RCWA, which returns the order
directly and also finds a finite partition of Z into residue classes that the
product permutes, acting affinely on each class, with cycle lengths 1, 2, 3, 4,
5, 7 and 8 on those classes, whose least common multiple is 840. Question 7.3
(page 16) asks which divisors of 840 occur.

## Proof and use

**Read status: claims checked; proof not verified.** Theorem 7.1 and Example
7.2 were read clause by clause in the TeX source and on the page image of page
15, the example's computation on page 16 in the TeX source. The proof (page 15)
applies
[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/theorem_6_4|Theorem 6.4]]:
at finite order the graph Γ(a, b) has no simple path of 15 edges that begins
and ends with a swap edge, so a finite path component has at most 13 edges and
a finite cycle component at most 12, and by the component formula of Theorem
2.2 (imported from the Bardakov–Iskra paper on horizontal class
transpositions, not read) the cycles of ab have lengths (n + 3)/2 ≤ 8 and
n/4 ≤ 3. The proof was read, not checked, and the order 840 in Example 7.2 was
not recomputed.

In the corpus,
[[kourovka_2026_notebook_unsolved_problems_group_theory/_index|the Kourovka
Notebook card]] records the footnote to 18.48 that cites this preprint, and
[[../wiki/problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|the
18.47 problem page]] records 18.48 as answered beside its own open question,
which the theorem does not touch.
[[../wiki/problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|The
21.74 problem page]] cites it as context on the order of products of two class
transpositions. No claim card consumes it.
