---
name: iskra_2026_finite_orders_products_two_class_transpositions_divide_840/theorem_6_4
title: "Theorem 6.4: infinite order through words of length 7"
desc: |
  For two class transpositions a and b, the product ab has infinite order if
  and only if some structurally admissible word of length 7 over the
  eight-letter alphabet is exactly interpretable by (a, b): its chain of seven
  linear Diophantine equations has an integer solution with distinct entries
  at indices of equal parity. Claims checked; proof not verified.
tags: []
sources: []
created: 2026-11-25T05:07:12Z
updated: 2026-11-25T05:07:12Z
---

# Theorem 6.4: infinite order through words of length 7

[[iskra_2026_finite_orders_products_two_class_transpositions_divide_840/_index|Source digest]]

***

## Statement

Setting (Sections 2 and 3, pages 2–5). Fix class transpositions
a = τ_{r1(m1),r2(m2)} and b = τ_{r3(m3),r4(m4)}, with the order of the two
classes in each fixed, and write (r_A, m_A), (r_B, m_B), (r_C, m_C),
(r_D, m_D) for (r1, m1), (r2, m2), (r3, m3), (r4, m4). The alphabet has eight
letters, ℓ, r, p, q and their barred forms, and each letter α carries a
four-letter word π(α) over {A, B, C, D}: π(ℓ) = BACD, π(r) = ABDC,
π(p) = BADC, π(q) = ABCD, π(ℓ̄) = DCAB, π(r̄) = CDBA, π(p̄) = CDAB and
π(q̄) = DCBA (page 4). A word α_1 ⋯ α_n is structurally admissible when, for
each i < n, the last two symbols of π(α_i) are the first two of π(α_{i+1}).
If the second and third
symbols of π(α) are X and Y, the letter α carries the equation
r_X + m_X u = r_Y + m_Y v, written E_α(u, v), and the word carries the chain
E_{α_1}(u_1, u_2), …, E_{α_n}(u_n, u_{n+1}). The word is exactly interpretable
by (a, b) when the chain has an integer solution (u_1, …, u_{n+1}) with
u_i ≠ u_j whenever i < j and i ≡ j modulo 2 (page 4).

**Theorem 6.4** (page 14). The product ab has infinite order if and only if
some word of length 7 is exactly interpretable by the pair (a, b).

Exact interpretability is defined only for structurally admissible words, so
the word in the theorem is one of them. There are finitely many such words of
length 7, since each letter admits exactly two successors (the table on page
14). The paper states no algorithm and no decidability corollary, and this page
draws none.

## Proof and use

**Read status: claims checked; proof not verified.** The statement was read
clause by clause in the TeX source and on the page image of page 14, with the
definitions of Section 3 on pages 4–5. The proof (pages 14–15) runs as follows.
If a word of length 7 is exactly interpretable, Lemma 6.3 gives it a factor in
one of finitely many orbits of words under relabeling, swapping a and b, and
reversal, every factor of an exactly interpretable word is exactly
interpretable (Lemma 3.3), Proposition 6.2 rules out four of those orbits, and
Corollaries 5.4 and 5.6 give infinite order for the others. Conversely,
infinite order forces, through Theorem 2.2, an infinite component of Γ(a, b) or
finite components of unbounded size, hence a simple path of 15 edges, which
Proposition 3.2 turns into an exactly interpretable word of length 7. Theorem
2.2 is imported from the Bardakov–Iskra paper on horizontal class
transpositions, not read, and the enumeration in Lemma 6.3 was not repeated.

In the corpus the theorem is context only.
[[../wiki/problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|The
21.74 problem page]] cites it for the order side of products of two class
transpositions, which differs from its question (b), whether every cycle is
finite: Kohl's computed table lists τ_{0(2),1(6)}·τ_{1(4),2(6)} as a product of
infinite order with only finite cycles, as
[[kohl_2011_cycle_structure_products_two_class_transpositions/_index|the Kohl
2011 card]] records.
[[../wiki/problems/class_transposition_groups/kourovka_18_47_three_class_transpositions/_index|The
18.47 problem page]] cites it beside the claim card
[[../wiki/theory/models_computation/L13481_two_transposition_finite_orbit_decision/_index|L13481]],
which decides whether every orbit of ⟨a, b⟩ is finite, a different property:
the orbits can all be finite while ab has infinite order.
