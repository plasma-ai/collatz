---
name: library/ddamulira_luca_rakotomalala_2017_matveev_carrier/theorem_2
title: "Theorem 2: the carried Matveev lower bound"
desc: |
  As printed on page 2 of arXiv:1707.07229v1 and attributed to Matveev: for
  η_1, ..., η_l in a real algebraic number field L of degree d_L, not 0 or 1,
  nonzero integers d_i, D = max{|d_i|, 3}, Λ = ∏ η_i^{d_i} − 1 ≠ 0 and
  "positive integers" A_j ≥ max{d_L h(η_j), |log η_j|, 0.16},
  log|Λ| > −1.4·30^{l+3} l^{4.5} d_L² (1 + log d_L)(1 + log D) A_1 ··· A_l.
tags: []
sources: []
created: 2026-09-09T18:00:49Z
updated: 2026-09-09T18:00:49Z
---

# Theorem 2: the carried Matveev lower bound

[[library/ddamulira_luca_rakotomalala_2017_matveev_carrier/_index|Source digest]]

***

## Statement

Setting (§2, page 2). The paper fixes its height first: for an algebraic
number η of degree d with minimal polynomial a_0 ∏_{i=1}^{d} (x − η^{(i)})
over the integers, it takes the logarithmic height to be

    h(η) = (1/d)(log|a_0| + Σ_{i=1}^{d} log max{|η^{(i)}|, 1}).

It then works in an algebraic number field L of degree d_L, with elements
η_1, ..., η_l of L other than 0 and 1 and nonzero integers d_1, ..., d_l,
and sets

    D = max{|d_1|, ..., |d_l|, 3}   and   Λ = ∏_{i=1}^{l} η_i^{d_i} − 1.

The A_j are required to be, in the print's words, "positive integers"
(page 2), bounded below by

    A_j ≥ h'(η_j) := max{d_L h(η_j), |log η_j|, 0.16}   for j = 1, ..., l.

The paper introduces the bound with the sentence "The following result is
due to Matveev [5]." and prints it as follows (page 2; the blackboard-bold
L and R of the print are set in plain type):

> **Theorem 2.** If Λ ≠ 0 and L ⊂ R, then
> log|Λ| > −1.4·30^{l+3} l^{4.5} d_L² (1 + log d_L)(1 + log D) A_1 A_2 ··· A_l.

## Proof and use

**Read status: claims checked; no proof in the carrier.** The setting and
statement were read on the page image of page 2 and in the text layer. The
paper gives no proof and cites Matveev's Izvestiya paper of 2000 as [5]
(Izv. Ross. Akad. Nauk Ser. Mat. 64, 125–180; Izv. Math. 64, 1217–1269),
held on [[library/matveev_2000_linear_forms/_index|the Matveev card]],
claims checked there: that card records the print's A_j as real numbers
bounded below by (2.1)/(2.4) (printed page 1219), so the "positive
integers" wording is the carrier's alone, h as the absolute logarithmic
height of Section 5 (printed pages 1225–1226), and this restatement as a
weakened multiplicative form of the real case of Corollary 2.3. The paper's own application (page 3) takes
l = 3, L = Q(√5), d_L = 2 and A_1 = log 5, A_2 = log α, A_3 = 2 log 2, which
are not integers.

In the corpus
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591's linear-forms
import row]] quotes this statement as its archimedean source, with D written
D_0 and Λ written Delta, and derives its corollaries with integer A_j so that
they hold under the wording as printed; at d_L = 1 the constant becomes
K_l = 1.4·30^{l+3} l^{4.5}, the row's K_2 and K_3. Cautions the print
supports: the theorem is stated for L ⊂ R only; the η_i must avoid 0 and 1;
the A_j must dominate |log η_j| and 0.16 as well as d_L h(η_j); and the bound
is multiplicative in Λ = ∏ η_i^{d_i} − 1, so passing to a linear form in
logarithms costs the row its additive corollary step.
