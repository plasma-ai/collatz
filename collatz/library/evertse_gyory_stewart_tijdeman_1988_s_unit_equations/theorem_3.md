---
name: library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_3
title: "Theorem 3: an effective height ceiling when there are s + 2 solutions"
desc: |
  If β_1 x' + β_2 y' = β_3 has at least s + 2 solutions in S-units, some
  S-equivalent integral triple (α_1, α_2, α_3) has every solution of
  α_1 x + α_2 y = α_3 satisfying
  max(h(x), h(y)) ≤ exp{(C_3 s)^{C_4 s} P^{2d+2}}, C_3, C_4 effectively
  computable from d and |D_K| (page 463); the ceiling is for the normalized
  triple.
tags: []
sources: []
created: 2026-09-09T17:57:39Z
updated: 2026-09-09T17:57:39Z
---

# Theorem 3: an effective height ceiling when there are s + 2 solutions

[[library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/_index|Source digest]]

***

## Statement

Setting: as on the
[[library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_2|Theorem 2
page]] — K, S, s = |S|, P, the multiplicative height h of (5), and the
S-equivalence (2).

Theorem 3 (page 463). Let K, S, s, P have the same meaning as in Theorem 2.
Let (β_1, β_2, β_3) ∈ (K*)³ be a triple for which the equation
β_1 x' + β_2 y' = β_3 in S-units x', y' has at least s + 2 solutions. Then
there is a triple (α_1, α_2, α_3) ∈ (O_K \ {0})³, S-equivalent to
(β_1, β_2, β_3), such that all solutions (x, y) of (1) satisfy

    max(h(x), h(y)) ≤ exp{(C_3 s)^{C_4 s} P^{2d+2}},

where C_3 and C_4 are effectively computable numbers depending only on d and
|D_K|.

Page 463 introduces it as the combination of Theorem 2 with Győry's explicit
upper bound for the heights of the solutions of (1) (Lemma 7, page 470):
any triple with more than s + 1 solutions is S-equivalent to an integral
triple whose solutions have heights below "an effectively computable number
independent of α_1, α_2, α_3".

## Proof and use

**Read status: claims checked; proof read, not verified.** The statement
was read on the page image of page 463 and the proof on page 475: by
Theorem 2 a triple with at least s + 2 solutions is S-equivalent to an
integral triple with log max h(α_i) ≤ (C_1 s)^{C_2 s} P^{d+1}, and Lemma 7
then bounds max(h(x), h(y)) for every S-unit solution of
α_1 x + α_2 y = α_3. The constants C_3 and C_4 are asserted effectively
computable; no numerical value was located on the pages read.

In the corpus
[[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|the
bounded-type hop-ceiling route]] reads the theorem, at the fixed odd pair
(m, m′), depth offset d′ and S = {∞, 2, 3}, as a dichotomy for the slice's
two-unknown equation m·x + (1 − m′·2^{d′})·y = 1, x = 3^d, y = 2^g: either at
most s + 1 = 4 hops, or every hop's (d, g) under one effective ceiling, with
the constants absolute since d = 1 and |D_K| = 1; the route flags the
reading as unprobed. Cautions the print supports: the ceiling is stated for
the solutions (x, y) of the S-normalized equation with the S-equivalent
integral triple, so the permutation, the factor λ and the S-unit factors of
(2) must be unwound before it bounds the original x', y' — the obligation
the route names; the heights are the multiplicative h of (5), so the ceiling
bounds 3^d and 2^g themselves; and the hypothesis is s + 2 = 5 solutions on
the slice, not any number above two.
