---
name: library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_2
title: "Theorem 2: at most s + 1 solutions outside height-bounded classes"
desc: |
  With s = |S|, infinite places included, and P ≥ 2 bounding the rational
  primes under the finite places of S, every triple not S-equivalent to an
  integral triple of multiplicative height at most exp{(C_1 s)^{C_2 s} P^{d+1}}
  gives (1) at most s + 1 solutions; C_1, C_2 explicitly computed from d and
  |D_K| (page 463); Baker's method.
tags: []
sources: []
created: 2026-09-09T17:57:39Z
updated: 2026-09-09T17:57:39Z
---

# Theorem 2: at most s + 1 solutions outside height-bounded classes

[[library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/_index|Source digest]]

***

## Statement

Setting: as on the
[[library/evertse_gyory_stewart_tijdeman_1988_s_unit_equations/theorem_1|Theorem 1
page]] — K of degree d with discriminant D_K and ring of integers O_K, S a
finite set of places containing the infinite ones, (1) α_1 x + α_2 y = α_3 in
S-units, S-equivalence (2). The height (page 462): for a non-zero algebraic
number α with minimal polynomial (4) F(X) = a_0 ∏_{i=1}^{n} (X − α_i) ∈ Z[X],

    (5)  h(α) = (|a_0| ∏_{i=1}^{n} max(1, |α_i|))^{1/n},

a multiplicative height; for C ≥ 1 only finitely many α ∈ K* have
h(α) ≤ C, and they can be effectively determined.

Theorem 2 (page 463). Let S be a finite subset of M_K of cardinality s,
containing all infinite places. Suppose that the rational primes
corresponding to the finite places in S do not exceed P (≥ 2). Let ℬ denote
the set of triples (β_1, β_2, β_3) ∈ (O_K \ {0})³ with

    max(h(β_1), h(β_2), h(β_3)) ≤ exp{(C_1 s)^{C_2 s} P^{d+1}},

where C_1 and C_2 are certain explicitly computed numbers depending only on
d and |D_K|. Then for each triple (α_1, α_2, α_3) ∈ (K*)³ which is not
S-equivalent to any of the triples in ℬ, the number of solutions of (1) is
at most s + 1.

Page 462 introduces it as an improvement of Győry's result "based on the
effective method of Baker and its p-adic analogue", giving "the upper bound
s + 1 for the number of solutions of all S-unit equations with the exception
of a finite set of S-equivalence classes which is, at least in principle,
effectively determinable"; page 463 notes that for t > 0 Theorem 2 implies
Győry's result, through inequality (6).

## Proof and use

**Read status: claims checked; proof not verified.** The statement and
its preamble were read on the page image of page 463. The proof (§4, pages
471–475) was read at low resolution for its structure only: an S-normalized
triple (β_1, β_2, β_3) with m = max h(β_i), the target (26)
m ≤ exp{(c_20 s)^{c_21 s} P^{d+1}}, β_1' = β_1/β_3 and β_2' = β_2/β_3,
s + 2 solutions of β_1' x + β_2' y = 1 ordered by (27), the key estimate
(28) proved in the two cases (a) N_S(β_1') ≤ m^{−d/4} and
(b) N_S(β_1') > m^{−d/4} (pages 471–473), then the linear-forms Lemma 6
(page 470) applied to |1 − y_i/y_j|_w on page 474; the
constants c_i are declared effectively or explicitly computable in d and
|D_K| (pages 467, 471) and no numerical value of C_1 or C_2 was located on
the pages read.

In the corpus the
[[research/g1_tower/bounded_bank_sunit_exclusion_l580/leads/est_uniform_count_check/_index|est_uniform_count_check
lead]] records Theorems 2 and 3 as the printed effective complement at n = 2
to the ineffective Evertse finiteness (at most s + 1 solutions outside
explicitly height-bounded triples), and
[[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|the
bounded-type hop-ceiling route]] uses the pair with Theorem 3 for its
effective slice dichotomy at S = {∞, 2, 3}, where s = 3, d = 1, |D_K| = 1
and P = 3, so the count is s + 1 = 4 and the constants are absolute.
Cautions: s counts every place of S, the infinite ones included; the
exceptional classes are those of integral triples up to the printed height
bound, whose size depends on the unread constants; and the count says
nothing about the size of the solutions, which is Theorem 3's business.
