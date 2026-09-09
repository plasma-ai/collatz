---
name: library/garaev_2018_steklov/theorem_1
title: "Theorem 1: the coset-interval count with its error term R"
desc: |
  Theorem 1 (page 60 of the Russian original): for a large prime p, a
  subgroup G of F_p^*, an interval I = {L + 1, ..., L + N} mod p with N < p,
  any x_0 in F_p^* and any fixed eps > 0, |x_0 G ∩ I| =
  (1 + O(p^{-eps/2})) |G||I|/p + O(R) with R = (|I|^{1/2} + |G|^{1/2} +
  |I|^{1/2}|G|^{3/8} p^{-1/8}) p^eps; the abstract states the (1 + o(1)),
  p^{o(1)} form the corpus transcribes.
tags: []
sources: []
created: 2026-09-09T20:44:20Z
updated: 2026-09-09T20:44:20Z
---

# Theorem 1: the coset-interval count with its error term R

[[library/garaev_2018_steklov/_index|Source digest]]

## Statement

Setting (page 59 of the Russian original): p is a large prime, F_p the
residue field modulo p, G a subgroup of the multiplicative group F_p^*,
and I = {L + 1, ..., L + N} (mod p) an interval of N = |I| < p elements.

THEOREM 1 (page 60). For any x_0 in F_p^* and any fixed constant ε > 0
the relation

    |x_0 G ∩ I| = (1 + O(p^{-ε/2})) |G||I|/p + O(R)

holds, where

    R = (|I|^{1/2} + |G|^{1/2} + |I|^{1/2}|G|^{3/8} / p^{1/8}) p^ε.

(Original: "Теорема 1. Для любого x_0 ∈ F_p^* и любой фиксированной
константы ε > 0 имеет место соотношение ..., где ..."; the translation
is this card's.)

The abstract (page 59) states the result as: if G is a subgroup of F_p^*
and I ⊂ F_p is an arithmetic progression, then
|G ∩ I| = (1 + o(1)) |G||I|/p + R, where
|R| < (|I|^{1/2} + |G|^{1/2} + |I|^{1/2}|G|^{3/8} p^{-1/8}) p^{o(1)}.
In the paper's notation (page 60) A ≲ B means |A| < |B| p^{o(1)}, that is,
|A| < c(ε) |B| p^ε for every ε > 0.

## Proof and use

**Read status: claims checked; proof not read.** The setting, the
theorem and the abstract were read on the page images of pages 59-60 of
the held Russian original (SHA-256 `620458b5...`, identified on the
source digest); the proof in section 4 (pages 63-64), which applies
Lemma 3 and Corollary 3 of section 3, was not read. The implied
constants in the two O-terms depend on the fixed ε and are not made
explicit, and the "large prime" threshold is unspecified; the English
translation's wording was not inspected.

[[research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count/_index|L419's
dlog_avoidance_count lead]] transcribes the abstract's form as the
"directly consumable count" for coset elements in an interval, records
that the o(1), p^{o(1)} and large-p threshold are not explicit, and
fences the statement to prime moduli; its
[[research/g2_divergence/coset_minimum_reduction_l419/leads/dlog_avoidance_count/evidence/_index|evidence]]
script evaluates the displayed core at prime conductors as a shape, never
a certified bound. The coset x_0 G and the interval I are the printed
hypotheses, so the lead's remark that multiplying by g^{-1} turns an
interval into a progression is not needed to reach the theorem. The
[[research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count/_index|L568
copy]] cites the estimate with its exponents "to be recomputed before
leaning". No claim consumes it.
