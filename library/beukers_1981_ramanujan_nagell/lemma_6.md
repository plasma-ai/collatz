---
name: beukers_1981_ramanujan_nagell/lemma_6
title: "Lemma 6: the three-solution gap principle for x² − D = 2^n"
desc: |
  For D > 0, D ≡ 1 (mod 8), D not a square, three solutions x² − D = 2^k,
  y² − D = 2^l, z² − D = 2^m with m > l > k ≥ 1 and y − x ≥ 6 force either
  the type III family with m − 2l = 1 and explicit (x, y, z, k, l, m), or
  m − 2l ≥ 51 (page 397): the gap principle behind Theorem 3.
tags: []
sources: []
created: 2026-09-09T17:59:05Z
updated: 2026-10-07T11:57:05Z
---

# Lemma 6: the three-solution gap principle for x² − D = 2^n

[[beukers_1981_ramanujan_nagell/_index|Source digest]]

***

## Statement

Lemma 6 (§5, page 397). Fix D > 0 with D ≡ 1 (mod 8) and D not a square,
and let positive integers x, y, z, k, l, m give three solutions
x² − D = 2^k, y² − D = 2^l, z² − D = 2^m whose exponents satisfy
m > l > k ≥ 1 and whose two smaller roots satisfy y − x ≥ 6. Then one of
two cases holds:

    (a)  m − 2l = 1, and the six numbers are
         (x, y, z, k, l, m) = ((2^{l−2} − 17)/3, (2^{l−2} + 1)/3,
                               (17·2^{l−2} − 1)/3, 5, l, 2l + 1);

    (b)  m − 2l ≥ 51.

Case (a) is the type III family of §6 (page 401): for
D = ((2^{l−2} − 17)/3)² − 32 with odd l ≥ 9 the equation has the three
solutions listed.

## Proof and use

**Read status: claims checked; proof read for its shape, not verified.**
The statement was read on the page image of page 397 and the proof on pages
397–399: k ≥ 3 may be assumed; 2^l ≥ y² − x² + 8 ≥ 12x + 44 gives l ≥ 7, and
l = 7 leaves only D = 41, excluded by Tables II and III, so l ≥ 8; x, y, z
are odd, (y − x)/2 · (y + x)/2 = 2^{l−2} − 2^{k−2} and
(z − y)/2 · (z + y)/2 = 2^{m−2} − 2^{l−2}; the factor 2^{l−2} divides one of
(z ± y)/2, which gives the parametrization u v = 2^{l−2} − 2^{k−2},
a(a·2^{l−2} + ε(u + v)) = 2^{m−l} − 1 with ε = ±1 and r = m − 2l + 2; the
displays (5)–(8) then show r = 1 is impossible, r = 3 gives case (a), and
r ≥ 5 forces r ≥ 53 through an inspection of Table II and divisibility
arguments. The paper applies the lemma on pages 402–403 in the proof of
Theorem 3 ("Applying Lemma 6 we find that m ≥ 51 + 2l"), where with the
upper bounds (13)–(14) it limits the number of solutions.

In the corpus
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|the
pair_rigidity_saturation route]] names the lemma within "Lemmas 4/6/8: the
2-adic gap principle and Padé determinant", among the printed costumes of
its cross-d rigidity engine in a survey-level novelty pass; the label names
no lemma singly, and this card reads the lemma as one of its gap
principles. It imports no statement. Cautions: the lemma fixes D and varies
the square and the power of two; the hypothesis y − x ≥ 6 excludes the
small-gap cases treated separately on page 403; and the conclusion is a gap
between exponents of a single equation, not a relation between two
equations with different D.
