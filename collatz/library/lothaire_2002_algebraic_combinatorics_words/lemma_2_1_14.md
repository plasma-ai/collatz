---
name: library/lothaire_2002_algebraic_combinatorics_words/lemma_2_1_14
title: "Lemma 2.1.14: mechanical words are balanced, aperiodic iff irrational"
desc: |
  Lemma 2.1.14 (chapter file page 51): a mechanical word with slope
  alpha is balanced of slope alpha, purely periodic if alpha is rational
  and aperiodic if alpha is irrational, for every intercept rho and for
  lower and upper words alike; with Theorem 2.1.5 it gives "a lower
  mechanical word of irrational slope is Sturmian at every intercept".
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-09-09T20:49:41Z
---

# Lemma 2.1.14: mechanical words are balanced, aperiodic iff irrational

[[library/lothaire_2002_algebraic_combinatorics_words/_index|Source digest]]

***

## Statement

Definitions (chapter file pages 42, 45, 47). Balanced words and the
height h(u) are as on
[[library/lothaire_2002_algebraic_combinatorics_words/theorem_2_1_5|Theorem 2.1.5]];
the slope of a finite word is π(u) = h(u)/|u| (page 44), and the slope
of an infinite balanced word x is α = lim π(x_n) over its prefixes
(Corollary 2.1.8, page 45), with |π(u) − α| ≤ 1/|u| for every nonempty
factor u (Proposition 2.1.10, (2.1.4)). Proposition 2.1.11 (page 46):
the slope of an infinite balanced word is rational if and only if the
word is eventually periodic. The lower and upper mechanical words
s_{α,ρ}(n) = ⌊α(n + 1) + ρ⌋ − ⌊αn + ρ⌋ and
s′_{α,ρ}(n) = ⌈α(n + 1) + ρ⌉ − ⌈αn + ρ⌉, n ≥ 0, with 0 ≤ α ≤ 1 and
real ρ, are defined on page 47; "mechanical word with slope α" covers
both, for any intercept.

**Lemma 2.1.14** (page 51). Let s be a mechanical word with slope α.
Then s is balanced of slope α. If α is rational, then s is purely
periodic. If α is irrational, then s is aperiodic.

Printed proof, as read (page 51). For s = s_{α,ρ} lower ("the proof is
similar for upper mechanical words"), the height of a factor
u = s(n)⋯s(n + p − 1) is h(u) = ⌊α(n + p) + ρ⌋ − ⌊αn + ρ⌋, so

    α|u| − 1 < h(u) < α|u| + 1,                                (2.1.12)

whence ⌊α|u|⌋ ≤ h(u) ≤ 1 + ⌊α|u|⌋: h(u) takes only two consecutive
values over the factors of a fixed length, so s is balanced, and
|π(u) − α| < 1/|u| shows α is its slope. For irrational α, s is
aperiodic by Proposition 2.1.11; for α = q/p,
⌊α(n + p) + ρ⌋ = q + ⌊αn + ρ⌋ for all n ≥ 0, so s(n + p) = s(n) and s is
purely periodic.

## Proof and use

**Read status: claims checked; proof read, not verified.** The lemma
and its proof were read on the page image of chapter file page 51,
with the definitions on pages 42–47 and Proposition 2.1.11 on page 46.
The proof is elementary and complete on the page for lower words; the
upper case is left as "similar". Nothing here is a verification.

Use. With Theorem 2.1.5 (balanced and aperiodic ⇒ Sturmian) the lemma
gives: a lower mechanical word of irrational slope is Sturmian —
aperiodic and 1-balanced — at every intercept ρ, which is the one
classical import of
[[theory/g2_divergence/z/L362_zk_fence_sentence/_index|L362]] and
[[theory/g2_divergence/z/L362_zk_fence_sentence/_proof|its proof]],
cited there as "Morse-Hedlund / Lothaire" and load-bearing only where
L362's plus side consumes 1-balance (its aperiodicity is re-proved
there). It is also the direction (iii) ⇒ (ii) of
[[library/lothaire_2002_algebraic_combinatorics_words/theorem_2_1_13|Theorem 2.1.13]].
The primary form is Morse–Hedlund's statement that the mechanical
series T(c, α), T′(c, α) are Sturmian for every pole c, on
[[library/morse_hedlund_1940_sturmian_trajectories/theorem_5_3|the 1940 card]].
Cautions: the intercept is arbitrary but the slope is normalized to
0 ≤ α ≤ 1; "balanced" is 1-balance; the lemma says nothing about
mechanical words being the only balanced words (that is Lemma 2.1.15,
and Example 2.1.16 shows it fails at rational slope).
