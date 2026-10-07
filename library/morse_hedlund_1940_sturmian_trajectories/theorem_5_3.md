---
name: morse_hedlund_1940_sturmian_trajectories/theorem_5_3
title: "Theorem 5.3: irrational Sturmian series are mechanical sequences"
desc: |
  Theorem 5.3 (page 19) with the mechanical sequences of Section 4
  (page 13): T(c, alpha) and T'(c, alpha) are Sturmian series of
  frequency alpha for every pole c, and a Sturmian series with
  irrational frequency alpha is T(c, alpha) or T'(c, alpha) for at least
  one c; the paper's frequency alpha is beta^{-1} = b's per cell, so the
  corpus's slope is alpha/(1 + alpha).
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T07:21:33Z
---

# Theorem 5.3: irrational Sturmian series are mechanical sequences

[[morse_hedlund_1940_sturmian_trajectories/_index|Source digest]]

***

## Statement

Setting (§ 2, page 3, and § 4, page 13). A cell-series is a two-sided
sequence ⋯aB_{−1}aB_0aB_1a⋯ of the symbols a, b whose cells B_n are
finite, possibly empty, blocks of b's; it is Sturmian if the b-lengths
of any two of its n-chains differ by at most one (Condition C), and its
frequency α is the limit of b_n/n (Theorem 2.2, page 4). For a positive
real α and an arbitrary real c, § 4 marks on the real axis the points

    ⋯, c − 2β, c − β, c, c + β, c + 2β, ⋯    (β = 1/α),    (4.0)

a set with *pole* c, and defines T(c, α) {T′(c, α)} as the cell-series
of the form (2.1) whose i-th cell B_i has as many b's as there are
points of (4.0) in the interval i ≤ x < i + 1 {i < x ≤ i + 1}. An
n-chain of T(c, α) or of T′(c, α) has b-length s_n or s_n + 1, where

    n = s_nβ + r_n        (0 ≤ r_n < β).                           (4.1)

"It follows that T(c, α) and T′(c, α) are Sturmian series", and since
α = 1/β = lim (s_n/n + r_n/(nβ)) = lim s_n/n, α is the frequency of
both (page 13). When α = 0 the set (4.0) is empty and T(c, 0) has no
b's. If c_1 ≡ c_2 mod β the sets (4.0) coincide and
T(c_1, α) ≡ T(c_2, α), T′(c_1, α) ≡ T′(c_2, α). Theorem 4.1 (page 14):
if α is irrational, T(c, α) and T(a, α) {T′(c, α) and T′(a, α)} are
identical if and only if c ≡ a mod β.

**Theorem 5.3** (page 19). Every Sturmian series U whose frequency α is
irrational coincides with T(c, α) or with T′(c, α) for some real c.

Companion statements read with it: Theorem 3.2 (page 8), the
b-lengths of an irrational Sturmian series satisfy
nα − 1 < b_n < nα + 1 (3.6) and take both integral values in that range
for each n, so an irrational series has no cell-period (a cell-period n
would make the frequency rational, as the proof of Theorem 3.2 notes);
Theorem 7.1 (page 22), the symbol sequences of Sturmian series are
exactly the Sturmian trajectories (Condition S: a-lengths and b-lengths
of equal-length blocks differ by at most one) other than ⋯bbbbb⋯ and
⋯bbabb⋯; Theorem 6.2 (page 20), a one-sided Sturmian beam with
irrational frequency α admits at least one and at most two Sturmian
continuations, so it is a beam of T(c, α) or T′(c, α) for at least one
real c (the proof reads this off Theorem 5.3); when there are two,
they are T(m, α) and T′(m, α) for a suitable integer m.

## Proof and use

**Read status: claims checked; proof not read.** Section 4's
definitions with (4.0)–(4.1) (page 13), Theorem 4.1 (page 14), Theorem
5.3 (page 19), Theorem 3.2 (page 8), Theorem 6.2 (page 20) and Theorem
7.1 (page 22) were read on the page images of the held archive.org
copy. The proof of Theorem 5.3 (page 19) runs through Lemma 5.1 and a
compactness argument on the poles a_n; it was not verified.

Bookkeeping. Counting the points c + kβ in [i, i + 1) shows that the
i-th cell of T(c, α) has ⌈(i + 1 − c)α⌉ − ⌈(i − c)α⌉ b's and that of
T′(c, α) has ⌊(i + 1 − c)α⌋ − ⌊(i − c)α⌋ (this card's reading of the
definition, not a printed display). With a ↦ 0 and b ↦ 1 the symbol
sequence of T(c, α) is therefore a two-sided mechanical word whose
slope, the density of b, is γ = α/(1 + α); the paper's α is the ratio
of b's to a's and may exceed 1. The pole c plays the role of the
corpus's intercept: the paper proves the Sturmian property for every
pole (page 13), and Theorem 4.1 shows distinct poles mod β give
distinct series.

Consumers.
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/lemma_package|L346's lemma package]]
states "Sturmian = 1-balanced aperiodic = mechanical with irrational
alpha (Morse-Hedlund)": the direction balanced aperiodic ⇒ mechanical
is this theorem (with Theorem 7.1 to pass from symbol words to
cell-series), the converse is § 4's statement that T(c, α), T′(c, α)
are Sturmian with aperiodicity from Theorem 3.2, and the equation with
complexity n + 1 is Theorem 3.7 for chains.
[[../wiki/theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]] and
[[../wiki/theory/g2_divergence/z/L362_zk_fence_sentence/_proof|its proof]]
import "a lower mechanical word of irrational slope is Sturmian —
aperiodic and 1-balanced — at every intercept (Morse-Hedlund /
Lothaire)": the "every intercept" clause is § 4's "for every pole c",
and the textbook form is Lothaire's Lemma 2.1.14 on
[[lothaire_2002_algebraic_combinatorics_words/lemma_2_1_14|the Lothaire card]].

Cautions. The paper's statements are for two-sided series; the
one-sided form is Theorem 6.2. The paper's "Sturmian" is the balanced
class, so the corpus's "Sturmian" corresponds to the paper's irrational
type. The upper mechanical word (ceilings) corresponds to T and the
lower one (floors) to T′, as the counts above show; the corpus's
normalization (slope in (0, 1), intercept modulo 1) differs
from the paper's (frequency in (0, ∞), pole modulo β).
