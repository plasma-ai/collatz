---
name: stephan_2026_minimal_word_transcendence/theorem_b
title: "Theorem B: an automatic word forces a transcendental constant"
desc: |
  For every x_0 ≥ 1, if the parity word w of the orbit x_{n+1} = ⌈3x_n/2⌉ is
  automatic, then K = lim x_n(2/3)^n is transcendental; equivalently an
  algebraic K forces w non-automatic. Page 4 of arXiv v2 (Theorem A of v1);
  the generic transcendental case is untouched (Remark 1.7).
tags: []
sources: []
created: 2026-11-25T05:18:01Z
updated: 2026-11-25T05:18:01Z
---

# Theorem B: an automatic word forces a transcendental constant

[[stephan_2026_minimal_word_transcendence/_index|Source digest]]

***

## Statement

Setting (pp. 1, 10–11). For a positive integer x_0, x_{n+1} = ⌈3x_n/2⌉ and
w_n = x_n mod 2 = 2x_{n+1} − 3x_n ∈ {0, 1}; K = x_0 + (1/3)Σ_{j≥0} w_j(2/3)^j,
which equals lim x_n(2/3)^n. A sequence is k-automatic when its k-kernel is
finite, and automatic when it is k-automatic for some k ≥ 2 (p. 2).

**Theorem B** (p. 4 of v2). Let x_0 ≥ 1. If the word w is automatic, then K is
transcendental. Equivalently, if K is algebraic, then w is not automatic.

In v1 the same statement is Theorem A. Remark 1.7 (p. 4) records its scope: K
is expected to be transcendental, so the second form's hypothesis is plausibly
never met, and the theorem is not a proof that w is non-automatic.

## Proof and use

**Read status: claims checked; proof not verified.** The statement was read
clause by clause in the text layer of p. 4 of v2, and the proof (§§5.1–5.3,
pp. 14–19) for its structure. Proof pointer: suppose K algebraic. If K is
irrational, Theorem A (Adamczewski–Faverjon's form of Cobham's 1968
conjecture) applied to Σ w_j(2/3)^j = 3(K − x_0) makes that sum rational or
transcendental, both impossible (Theorem 5.1). If K is rational, Theorem 5.9
gives P(w, m) > Cm for some m for every C, which Cobham's linear bound for
automatic sequences forbids. Theorem A is derived in the paper's Lean
development from two cited lemmas of Adamczewski and Faverjon; the rational
half rests on the subspace theorem, a cited axiom. The paper reports the whole
argument verified in Lean on its four cited axioms; nothing was built here,
and [[stephan_2026_minimal_word_transcendence/_index|the source card]] gives
the repository and its toolchain.

Use: context only. By Mahler's recurrence (2) every Z-number α equals the
constant K of the orbit from x_0 = ⌊α⌋, but the theorem constrains the
arithmetic nature of K, not the size of its fractional parts {K(3/2)^n}, and
settles no instance of
[[../wiki/problems/diophantine/mahler_three_halves_problem/_index|Mahler's
question]]. Cautions: the conclusion is conditional on automaticity, which is
expected to fail; the manuscript is unrefereed.
