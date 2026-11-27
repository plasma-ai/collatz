---
name: iskra_2026_finite_orders_products_two_class_transpositions_divide_840
title: "Iskra (2026): finite orders of products of two class transpositions divide 840"
desc: |
  Iskra's unrefereed preprint, read as arXiv:2610.01793v1, which the Kourovka
  Notebook cites as the answer to Kohl's 18.48: a product of two class
  transpositions of finite order has order dividing 840 (Theorem 7.1), 840
  is attained (Example 7.2, by Kohl's RCWA computation), and infinite order
  holds exactly when some word of length 7 is exactly interpretable by the
  pair (Theorem 6.4); Lemma 6.1 is the routing bound of the two-generator
  finite-orbit argument. Claims checked; proofs not verified.
tags: []
sources: []
license: reserved
created: 2026-11-25T05:07:12Z
updated: 2026-11-25T14:39:13Z
---

# Iskra (2026): finite orders of products of two class transpositions divide 840

[[_index|..]]

[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/lemma_6_1|lemma_6_1]]: For class transpositions a = τ_{r1(m1),r2(m2)} and b = τ_{r3(m3),r4(m4)},
if the pairs (r3 + m3u, r4 + m4u) modulo gcd(m1, m2) take three of the four
values (r_i, r_j), i, j ∈ {1, 2}, then gcd(m1, m2) divides r1 − r2, which
a class transposition excludes; the routing bound of the two-generator
finite-orbit argument. Claims checked; proof not verified.

[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/theorem_6_4|theorem_6_4]]: For two class transpositions a and b, the product ab has infinite order if
and only if some structurally admissible word of length 7 over the
eight-letter alphabet is exactly interpretable by (a, b): its chain of seven
linear Diophantine equations has an integer solution with distinct entries
at indices of equal parity. Claims checked; proof not verified.

[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/theorem_7_1|theorem_7_1]]: If the product ab of two class transpositions has finite order, that order
divides 840 = lcm(1, …, 8); Example 7.2 reports order 840 for
τ_{0(40),18(28)}·τ_{4(42),5(15)}. The answer the Kourovka Notebook cites
for Kohl's 18.48. Claims checked; proof not verified; the example's order
is Kohl's RCWA computation, not reproduced.

***

## Source and access

Alex Iskra, *Finite Orders of Products of Two Class Transpositions Divide
840*, preprint,
[arXiv:2610.01793v1](https://arxiv.org/abs/2610.01793v1) [math.GR],
submitted 1 October 2026, 17 pages. The arXiv record, read 2026-11-25, lists
this one version and no journal reference. The edition read is that version:
its TeX source, in full, and its PDF (https://arxiv.org/pdf/2610.01793v1),
read for the page numbers and for the page images of pages 12, 14 and 15;
printed and file page numbers agree. The Kourovka Notebook prints the
author as A. Iskra at 18.48, and its index of names lists that solution under
Iskra A. L., the name it gives V. G. Bardakov's coauthor at 21.8; the preprint
builds on two Bardakov–Iskra papers, on horizontal class transpositions (Math.
Notes 118 (2025)) and on slanted ones (J. Group Theory 29 (2026)), neither
read. The paper's declaration states that the author used the AI system
ChatGPT-5.6 Sol to help check parts of the arguments, to search for the
order-840 example and to translate and edit the text; its acknowledgments
thank S. Kohl for verifying that example's order and for checking the
manuscript.

**Terms.** The arXiv record names arXiv's non-exclusive distribution license,
with other rights reserved.
No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.

## Digest and reading status

Section 2 (pages 2–4) fixes, for 0 ≤ r < m, the class r(m) = {r + mk : k ∈ Z}
and, for disjoint classes, the class transposition τ_{r1(m1),r2(m2)}
interchanging r1 + km1 with r2 + km2 for every integer k, as Kohl defines it;
it fixes a = τ_{r1(m1),r2(m2)} and b = τ_{r3(m3),r4(m4)} and builds their graph
Γ(a, b), whose vertices are copies of the points of the four classes, labeled
A, B, C and D, with an edge for each swap of a or of b and an edge joining a
copy in a's support to a copy in b's support of the same integer.
Theorem 2.2, taken from the Bardakov–Iskra paper on horizontal class
transpositions, gives the order of ab as the least common multiple of |C|/4
over the finite cycle components C, (|C| + 3)/2 over the finite path
components, and ∞ when a component is infinite. Section 3 (pages 4–6) codes
the paths of Γ(a, b) by words over an eight-letter alphabet, each word with a
chain of linear Diophantine equations in the parameters of its edges; a word is
exactly interpretable by (a, b) when the chain has an integer solution whose
entries at indices of equal parity are distinct, which is the case exactly when
the path is simple (Proposition 3.2). Sections 4 and 5 (pages 7–12) repeat
blocks of solutions and give sufficient conditions for infinite order. Section
6 (pages 12–15) states a residue lemma (Lemma 6.1), argues that four
six-letter words are ruled out (Proposition 6.2), argues by an enumeration that
every admissible word of length 7 has a factor in the classes treated before
(Lemma 6.3) and concludes the criterion for infinite order (Theorem 6.4).
Section 7 (pages 15–16) states the bound 840 (Theorem 7.1), gives a pair whose
product has order 840 (Example 7.2) and asks which divisors of 840 occur
(Question 7.3).

Three results have pages:
[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/lemma_6_1|Lemma 6.1]]
(page 12), at most two of the four residue pairs;
[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/theorem_6_4|Theorem 6.4]]
(page 14), the criterion for infinite order; and
[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/theorem_7_1|Theorem 7.1]]
(page 15), with Example 7.2, the bound 840 and its sharpness.

**Read status: claims checked; proofs not verified.** Lemma 6.1, Theorem 6.4,
Theorem 7.1 and Example 7.2 were read clause by clause in the TeX source and on
the page images of pages 12, 14 and 15, with the definitions of Sections 2 and
3 they use. The rest of the paper, its proofs included, was read through in the
TeX source; no proof was checked. Theorem 2.2 and Lemma 2.1 are imported from
the Bardakov–Iskra paper, which was not read; Lemma 6.3 rests on a hand
enumeration of word sets that was not repeated; and the order 840 in Example
7.2 is Kohl's computation with the GAP package RCWA as the paper reports it,
not reproduced. The preprint is unrefereed. The notebook's footnote records the
editors' marking of 18.48 as solved; it is not a verification.

**Bears on.**
[[kourovka_2026_notebook_unsolved_problems_group_theory/_index|The Kourovka
Notebook card]] records the footnote of 18.48 that cites this preprint as the
answer, and
[[../wiki/problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|the
18.47 problem page]] records it as the answered neighbor of an open question it
does not touch, three generators and their orbits against two generators and
the order of their product.
[[../wiki/research/models_computation/ct_finite_orbits/two_generators|The
two-generator finite-orbit argument]] proves its routing bound, its Lemma 2,
on its own and cites Lemma 6.1 as the same bound in print; it uses neither the
bound 840 nor its proof.
[[../wiki/problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|The
21.74 problem page]] cites Theorems 6.4 and 7.1 as context: they concern the
order of a product of two class transpositions, while 21.74 (b) asks whether
all of its cycles are finite, which can hold at infinite order. No claim card
consumes the source.
