---
name: lothaire_2002_algebraic_combinatorics_words/theorem_2_1_13
title: "Theorem 2.1.13: Sturmian, balanced aperiodic, irrational mechanical"
desc: |
  Theorem 2.1.13 (chapter file page 51): for an infinite word s over
  {0, 1}, (i) s is Sturmian, (ii) s is balanced and aperiodic, (iii) s is
  irrational mechanical are equivalent; proved from Theorem 2.1.5 and
  Lemmas 2.1.14-2.1.15, and attributed by the chapter's notes to Morse
  and Hedlund (1940).
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T19:35:41Z
---

# Theorem 2.1.13: Sturmian, balanced aperiodic, irrational mechanical

[[lothaire_2002_algebraic_combinatorics_words/_index|Source digest]]

***

## Statement

Definitions (chapter file pages 41–42, 47–48). Sturmian (P(s, n) = n + 1
for all n ≥ 0), balanced (δ(x, y) ≤ 1 on equal-length factors) and
aperiodic (not eventually periodic) are as on
[[lothaire_2002_algebraic_combinatorics_words/theorem_2_1_5|Theorem 2.1.5]].
Given two real numbers α and ρ with 0 ≤ α ≤ 1, the two infinite words
s_{α,ρ}, s′_{α,ρ}: N → A are defined by

    s_{α,ρ}(n)  = ⌊α(n + 1) + ρ⌋ − ⌊αn + ρ⌋,
    s′_{α,ρ}(n) = ⌈α(n + 1) + ρ⌉ − ⌈αn + ρ⌉        (n ≥ 0);

s_{α,ρ} is the *lower mechanical word* and s′_{α,ρ} the *upper
mechanical word* with *slope* α and *intercept* ρ; if ρ − ρ′ is an
integer the words coincide, so one may assume 0 ≤ ρ < 1 or 0 < ρ ≤ 1
(page 47). A word is *irrational mechanical* (respectively *rational
mechanical*) if it is s_{α,ρ} or s′_{α,ρ} for an irrational
(rational) α (page 48, whose sentence names the two cases in crossed
order, an evident misprint).

**Theorem 2.1.13** (page 51). Let s be an infinite word. The following
are equivalent:
  (i) s is Sturmian;
  (ii) s is balanced and aperiodic;
  (iii) s is irrational mechanical.

Lemma 2.1.14 (page 51). Let s be a mechanical word with slope α. Then
s is balanced of slope α. If α is rational, then s is purely periodic.
If α is irrational, then s is aperiodic.

Lemma 2.1.15 (pages 51–52). Let s be a balanced infinite word. If s is
aperiodic, then s is irrational mechanical. If s is purely periodic,
then s is rational mechanical.

Proof of the theorem, as printed (page 52): (i) ⇔ (ii) is Theorem
2.1.5; irrational mechanical ⇒ balanced aperiodic is Lemma 2.1.14;
balanced aperiodic ⇒ irrational mechanical is Lemma 2.1.15. Example
2.1.16 (page 52): the balanced word 01^ω, of slope 1, is not
mechanical, so the converse of Lemma 2.1.14 fails for rational slopes.

## Proof and use

**Read status: claims checked; proof read for its dependencies, not
verified.** The definitions (pages 47–48), the theorem, both lemmas, the
proof of the theorem and Example 2.1.16 (pages 51–52) were read on the
page images of the chapter file. Lemma 2.1.14's proof uses the formula
x′ − x − 1 < ⌊x′⌋ − ⌊x⌋ < x′ − x + 1 and Proposition 2.1.11; Lemma
2.1.15's proof (attributed in the notes to Tijdeman (1996)) uses
Corollary 2.1.8 and Propositions 2.1.7, 2.1.10 and 2.1.11; none is
verified here. The notes (page 96) state "Theorem 2.1.13 is also from
Morse and Hedlund (1940)"; the primary forms are § 4 and Theorem 5.3 on
[[morse_hedlund_1940_sturmian_trajectories/theorem_5_3|the 1940 card]],
in a different normalization (frequency = ratio of b's to a's, pole
instead of intercept).

Use.
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/lemma_package|L346's lemma package]]
states "Sturmian = 1-balanced aperiodic = mechanical with irrational
alpha (Morse-Hedlund)": exactly (i) ⇔ (ii) ⇔ (iii), Lothaire's
"balanced" being the corpus's 1-balanced.
[[../wiki/theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]] and
[[../wiki/theory/g2_divergence/z/L362_zk_fence_sentence/_proof|its proof]] use
the direction (iii) ⇒ (i), (ii) for lower mechanical words at every
intercept, which is Lemma 2.1.14 with Theorem 2.1.5 (see
[[lothaire_2002_algebraic_combinatorics_words/lemma_2_1_14|the lemma's page]]).
Cautions: mechanical words are normalized to 0 ≤ α ≤ 1 and ρ modulo 1;
the theorem is for one-sided words (page 50 notes that for two-sided
words it holds only with restrictions, pointing to Problem 2.1.1, page
89); "aperiodic" means not eventually periodic, and Lemma 2.1.15's
second clause needs "purely periodic", not "eventually periodic"
(Example 2.1.16).
