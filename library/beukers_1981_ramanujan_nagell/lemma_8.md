---
name: beukers_1981_ramanujan_nagell/lemma_8
title: "Lemma 8: the two-solution gap principle from the unit group of Q(√d)"
desc: |
  For D > 0, D ≡ 1 (mod 8), D not a square, two solutions A'² − D = 2^{n'},
  A² − D = 2^n with n > n' and 2^{n'} > 49D force
  n > (1/8.8)(log D/log 2)(2^{n'}/D)^{1/2} (page 399): the gap principle from
  the unit group of Q(√d) that, with Corollary 1, bounds the second-largest
  solution in Theorem 3.
tags: []
sources: []
created: 2026-09-09T17:59:05Z
updated: 2026-10-07T11:57:05Z
---

# Lemma 8: the two-solution gap principle from the unit group of Q(√d)

[[beukers_1981_ramanujan_nagell/_index|Source digest]]

***

## Statement

Lemma 7 (§5, page 399), which the proof uses: for a square-free d ∈ N with
d ≡ 1 (mod 8) and d > 1, if integers a, A, B, p, q ≠ 0 satisfy
(A + B√d)/2 = ((p + qB√d)/2)^a with exponent a > 1 and parity p ≡ qB
(mod 2), then the exponent is a = 2 and p, q ∈ {−1, 1}.

Lemma 8 (page 399). Fix D > 0 with D ≡ 1 (mod 8) and D not a square, and
let A'² − D = 2^{n'} and A² − D = 2^n be two solutions with n > n' and with
the smaller power of two already large, 2^{n'} > 49D. Then the larger
exponent satisfies

    n > (1/8.8) (log D/log 2) (2^{n'}/D)^{1/2}.

## Proof and use

**Read status: claims checked; proof read for its shape, not verified.**
The statement and Lemma 7 were read on the page image of page 399 and the
proof on pages 399–401: write D = B²d with d square-free, d ≠ 1; factor
A² − B²d = 2^n in Q(√d) as ((A − B√d)/2)((A + B√d)/2) = 2^{n−2}, so
((A + B√d)/2) = 𝔞^{n−2} for an ideal 𝔞 dividing 2; the least positive e
for which 𝔞^e has a generator (a + β√d)/2 with B | β gives (9)
(A + B√d)/2 = ± ν^r σ^{(n−2)/e} for a unit ν generating the units of that
shape and some r ∈ Z, and likewise for A' with r', n'; conjugating and
dividing yields the inequalities (11)–(12), Lemma 7 excludes
r/(n − 2) = r'/(n' − 2), and the gap |r'/(n' − 2) − r/(n − 2)| ≥
1/((n − 2)(n' − 2)) between distinct fractions, together with
u = |log|ν̃/ν|| > log D/1.05, gives the lemma. The paper applies it on page
402 in the proof of Theorem 3: with Corollary 1's n < 435 + 10 log D/log 2
it bounds the second-largest exponent by (13) n' < 21 + log D/log 2.

In the corpus
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|the
pair_rigidity_saturation route]] names the lemma among the printed costumes
of its cross-d rigidity engine, within the collective label "Lemmas 4/6/8:
the 2-adic gap principle and Padé determinant", in a survey-level novelty
pass; the label names no lemma singly, and this card reads the lemma as one
of its gap principles. It imports no statement. Cautions: the proof is an
argument in the unit group of a real quadratic field, not a 2-adic one, so
the label's "2-adic" does not describe this lemma's proof; the lemma needs
2^{n'} > 49D, so it says nothing about two small solutions; and it fixes D,
relating two exponents of a single equation.
