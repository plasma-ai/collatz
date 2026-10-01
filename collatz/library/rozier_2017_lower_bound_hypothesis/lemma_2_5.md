---
name: library/rozier_2017_lower_bound_hypothesis/lemma_2_5
title: "Lemma 2.5: the product formula for T^{(j)}(n)/n"
desc: |
  For 1 ≤ q ≤ j and n ∈ I(j, q), T^{(j)}(n)/n = 2^{-j} ∏_{k=0}^{q−1}
  (3 + m_k^{-1}), the m_k being the odd terms among the first j iterates;
  page 11, display (11), a generalization of Eliahou's cycle formula.
tags: []
sources: []
created: 2026-09-09T18:03:29Z
updated: 2026-09-09T18:03:29Z
---

# Lemma 2.5: the product formula for T^{(j)}(n)/n

[[library/rozier_2017_lower_bound_hypothesis/_index|Source digest]]

***

## Statement

Setting (pages 8–9). T(n) = (3n + 1)/2 for odd n, n/2 for even n;
I(j, q) is the set of positive integers n whose vector
(n, T(n), …, T^{(j−1)}(n)) contains exactly q odd terms (no bound on n).

**Lemma 2.5** (page 11). Let 1 ≤ q ≤ j and n ∈ I(j, q). Then

    T^{(j)}(n) / n = 2^{-j} ∏_{k=0}^{q−1} (3 + m_k^{-1})              (11)

where m_0, …, m_{q−1} are the odd terms in the sequence
(T^{(k)}(n))_{k=0}^{j−1}.

The paper introduces it as "a generalization of a formula by Eliahou [4]
regarding all cycles of the T function" (page 11).

## Proof and use

**Read status: claims checked; proof read, not independently
verified.** Statement and proof were read on the page image of page 11.
The proof telescopes T^{(j)}(n)/n = ∏_{k<j} T^{(k+1)}(n)/T^{(k)}(n), each
odd term m_k contributing (3 + m_k^{-1})/2 and each of the j − q even
terms contributing 1/2.

The lemma is the paper's engine: the proof of Theorem 2.6 (pages 12–13)
and the proof of Lemma 3.1 (page 15) both start from it. In the corpus,
[[research/spine_potential/g2_prime_top_density_kill_l528/routes/face_freeze_anchor_form/_index|L528's face_freeze_anchor_form route]]
names "Eliahou 1993–Rozier Lemma 2.5" as the odd-clock bank-product
identity nearest to its even-step product. Caution: the product runs
over the odd terms among the first j terms n, …, T^{(j−1)}(n), including
n itself when n is odd, and T^{(j)}(n) is the (j+1)-st term.
