---
name: beukers_1981_ramanujan_nagell/lemma_4
title: "Lemma 4: the Padé determinant of consecutive approximant pairs"
desc: |
  For the hypergeometric Padé pairs (G, H) of Lemma 1 and (G*, H*) of the
  next index pair, G*(z) H(z) − H*(z) G(z) = c z^{n+1} with a constant c ≠ 0
  (page 392): the determinant that lets one of two approximant pairs be chosen
  with a non-zero remainder in the proof of Theorem 1.
tags: []
sources: []
created: 2026-09-09T17:59:05Z
updated: 2026-10-07T19:24:43Z
---

# Lemma 4: the Padé determinant of consecutive approximant pairs

[[beukers_1981_ramanujan_nagell/_index|Source digest]]

***

## Statement

Setting (§1, page 390): F(a, β, γ, z) = 1 + (aβ/(1·γ)) z +
(a(a + 1)β(β + 1)/(1·2·γ(γ + 1))) z² + ... is the hypergeometric series.
Lemma 1 (page 390): for positive integers n_1 ≤ n_2 with n = n_1 + n_2,
the functions G(z) = F(−1/2 − n_2, −n_1, −n, z) and
H(z) = F(1/2 − n_1, −n_2, −n, z) are polynomials, of degrees n_1 and n_2,
and the remainder G(z) − √(1 − z) H(z) equals z^{n+1} G(1) E(z) with
E(z) = F(n_2 + 1, n_1 + 1/2, n + 2, z)/F(n_2 + 1, n_1 + 1/2, n + 2, 1).

Lemma 4 (page 392). Let G*, H* be the approximants of Lemma 1 for the next
index pair (n_1 + 1, n_2 + 1), with n + 2 in place of n:

    G*(z) = F(−1/2 − (n_2 + 1), −(n_1 + 1), −(n + 2), z),
    H*(z) = F(1/2 − (n_1 + 1), −(n_2 + 1), −(n + 2), z).

Then the determinant G*(z) H(z) − H*(z) G(z) equals c · z^{n+1} for a
non-zero constant c.

## Proof and use

**Read status: claims checked; proof read, not verified.** The statement
and its proof were read on the page image of page 392: by Lemma 1,
G − √(1 − z) H = z^{n+1} F and G* − √(1 − z) H* = z^{n+3} F* for
hypergeometric F, F*; eliminating √(1 − z) shows G* H − H* G divisible by
z^{n+1}, and it is a polynomial of degree n + 1, so it equals c z^{n+1}; "a
calculation of the coefficient of z^{n+1}" shows c ≠ 0. The paper uses the
lemma on page 393, in the proof of Theorem 1: the two choices of n_1 with
n = 2n_1 + λ give two approximant pairs, and if the remainder K of (2)
vanished for both, (G H* − G* H)(δ/w) would vanish, which Lemma 4 forbids;
the same step recurs on page 406 in the proof of Theorem 5.

In the corpus
[[../wiki/research/spine_potential/g1_tower_kill_l527/routes/pair_rigidity_saturation/_index|the
pair_rigidity_saturation route]] names the lemma within "Lemmas 4/6/8: the
2-adic gap principle and Padé determinant", among the printed costumes of
its cross-d rigidity engine in a survey-level novelty pass; the label names
no lemma singly, and this card reads its "Padé determinant" as this lemma.
It imports no statement. Cautions: the lemma is a polynomial identity for
approximants to √(1 − z), used at the argument δ/w with w = 2^{15} for
Theorem 1 (and at Δ/w, w an odd power of N, for Theorem 5); nothing in it
concerns powers of 3.
