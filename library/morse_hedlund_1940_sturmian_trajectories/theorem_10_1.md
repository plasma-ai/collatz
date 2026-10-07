---
name: morse_hedlund_1940_sturmian_trajectories/theorem_10_1
title: "Theorem 10.1: the recurrency function R(n, α)"
desc: |
  Theorem 10.1 (page 32) with (10.15) and (11.2) (page 33): for
  irrational frequency alpha, with D_nu the convergent denominators of
  gamma = alpha/(1 + alpha), the recurrency function is
  R(n, alpha) = D_{nu+1} + D_nu + n - 1 for D_nu <= n < D_{nu+1}; it
  increases by one except at the denominators, where
  R(D_nu, alpha) = D_{nu+1} + 2 D_nu - 1.
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T07:21:33Z
---

# Theorem 10.1: the recurrency function R(n, α)

[[morse_hedlund_1940_sturmian_trajectories/_index|Source digest]]

***

## Statement

Setting (§ 7, pages 22–24). A trajectory Ω is a two-sided sequence of
the symbols a and b up to shift; it is Sturmian if the a-lengths
(b-lengths) of any two m-blocks with the same m differ by at most one
(Condition S), and its frequency α is that of any Sturmian series
representing it (page 23). Ω is *recurrent* if for every positive
integer n there is an integer m such that each m-block of Ω contains a
copy of every n-block of Ω; the least such m is the n-th *recurrency
index* R(n), and R(n) is the *recurrency function* of Ω (pages 23–24).
By
[[morse_hedlund_1940_sturmian_trajectories/theorem_7_2|Theorem 7.2]]
an irrational Sturmian trajectory is recurrent and its recurrency
function R(n, α) depends only on α. § 10 treats "the case in which α
is irrational" (page 29); page 32 recalls γ = α(1 + α)^{−1}, writes
γ = [d_0, d_1, d_2, ⋯] for its continued fraction and C_ν/D_ν for the
corresponding ν-th convergent.

**Theorem 10.1** (page 32). As n passes from n − 1 to n, the recurrency
function R(n, α) grows by exactly one unless n is a denominator D_ν of
γ = α(1 + α)^{−1}; at those exceptional values of n,

    R(D_ν, α) = D_{ν+1} + 2D_ν − 1        (ν ≥ 0)              (10.13)

the relation beginning at D_1 when D_0 = D_1. These two rules fix
R(n, α) for every positive integer n.

Displays of the proof (page 32): according to (8.6) and (9.1),

    R(n, α) = ρ(n, γ) = E{l(n + 1, γ), γ} + n − 1;             (10.14)

if D_{ν−1} ≤ n < D_ν, it follows from (10.14) and (10.9) that

    R(n, α) = D_ν + D_{ν−1} + n − 1,                            (10.15)

and consequently, if D_{ν−1} < n < D_ν,

    R(n, α) = D_ν + D_{ν−1} + n − 1 = R(n − 1, α) + 1.    (10.16)

Section 11 (page 33) restates this for irrational α with the
denominators 1 = D_0 ≤ D_1 < D_2 < ⋯ (11.1): given a positive integer
n there is a unique non-negative integer ν with D_ν ≤ n < D_{ν+1}, and

    R(n, α) = D_{ν+1} + D_ν + n − 1    (D_ν ≤ n < D_{ν+1}),    (11.2)

whence

    2 + D_ν/(D_{ν+1} − 1) ≤ R(n, α)/n ≤ 2 + (D_{ν+1} − 1)/D_ν.   (11.3)

For rational frequency q/p the paper records the period p + q and
R(n, q/p) = p + q + n − 1 for n ≥ p + q (page 29, read on the text
layer; the case is not part of the theorem).

## Proof and use

**Read status: claims checked; proof not read.** The statement and the
displays (10.13)–(10.16) and (11.1)–(11.3) were read on the page images
of pages 32 and 33 of the held archive.org copy, and the standing
hypothesis of § 10 on the text layer of page 29. The proof rests on
§ 8's derivation (8.6) (page 26), Theorem 9.1's formula (9.1) (page 27)
through the ergodic function E(ε, α) and the shortest-interval function
l(n, α) of the rotation by β = 1/α, and Lemmas 10.0–10.3 (pages
29–32), none of which is verified here.

Bookkeeping for the corpus's notation: the paper's frequency α counts
b's per cell (α ∈ (0, ∞)), and γ = α/(1 + α) is the density of b in the
symbol sequence, that is, the slope of the corpus's mechanical words
with b ↦ 1. So the D_ν are the convergent denominators q_m of the
slope, and (11.2) reads: every block of length n with q_m ≤ n < q_{m+1}
occurs in every block of length n + q_{m+1} + q_m − 1. The window
statement is for two-sided trajectories; a one-sided mechanical word is
a ray of such a trajectory, so every window of that length in the
one-sided word contains every factor of length n of the trajectory,
hence of the word.

The corpus consumes exactly this form.
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/lemma_package|L346's lemma package]]
states it as the classical occurrence input of its Jaw 3: "every factor
of length n with q_m ≤ n < q_{m+1} occurs in every window of length
n + q_{m+1} + q_m − 1 of every word with the same angle (Morse-Hedlund
recurrence function)", the word-independence being Theorem 7.2;
[[../wiki/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
and
[[../wiki/theory/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index|L584]]
absorb their intercept quantifier through the same window, written with
h_m for q_m, and L583's evidence script `intercept_uniform.py` encodes
the bound as N + h_{m+2} + h_{m+1} − 1 for a plateau factor of length
N = h_{m+1} + h_m − 2, that is, for h_{m+1} ≤ N < h_{m+2}; L583's
verification report and the L571 batch report asset read the card's
premise as "the complete classical Morse–Hedlund recurrence theorem"
with R_β(n) = n − 1 + q_k + q_{k−1}, the same formula with the index
shifted. The held survey
[[alessandri_berthe_1998_three_distance_theorems/_index|Alessandri–Berthé (1998)]]
proves it as its Theorem 11 from the three distance and three gap
theorems.

Cautions. The theorem needs α irrational; the half-open range
D_ν ≤ n < D_{ν+1} matters at n = D_ν, where (10.13) and (11.2) agree.
L346's phrase "linearly recurrent" is not this theorem's: by (11.3),
R(n, α)/n stays bounded exactly when the partial quotients of γ are
bounded, and Corollary 11.1 to Theorem 11.5 (page 39; summarized on
page 2) makes the lim sup of R(n, α)/(n log n) infinite for almost all
α; the exact window (11.2) is what the consumers use, and it holds for
every irrational α.
