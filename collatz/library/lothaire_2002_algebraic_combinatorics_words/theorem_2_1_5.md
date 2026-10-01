---
name: library/lothaire_2002_algebraic_combinatorics_words/theorem_2_1_5
title: "Theorem 2.1.5: Sturmian iff balanced and aperiodic"
desc: |
  Theorem 2.1.5 (chapter file page 43): an infinite word x over {0, 1}
  is Sturmian (P(x, n) = n + 1 for all n) if and only if it is balanced
  and aperiodic; read as a dichotomy, a balanced infinite word is
  Sturmian or eventually periodic. Uses chapter 1's Theorem 1.3.13,
  held in the chapter 1 file, unread.
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-09-09T20:49:41Z
---

# Theorem 2.1.5: Sturmian iff balanced and aperiodic

[[library/lothaire_2002_algebraic_combinatorics_words/_index|Source digest]]

***

## Statement

Definitions (chapter file pages 41–42). Words are over A = {0, 1}. The
complexity of an infinite word x is P(x, n) = Card(F_n(x)), the number
of factors of length n. A *Sturmian word* is an infinite word s such
that P(s, n) = n + 1 for any integer n ≥ 0. The *height* h(x) of a word
is its number of letters equal to 1; the *balance* of two words x, y of
the same length is δ(x, y) = |h(x) − h(y)|; a set of words X is
*balanced* if x, y ∈ X, |x| = |y| ⇒ δ(x, y) ≤ 1; a finite or infinite
word is balanced if the set of its factors is balanced. Proposition
2.1.2 (page 42): if X is a factorial balanced set of words then
Card(X ∩ A^n) ≤ n + 1 for all n ≥ 0. Proposition 2.1.3 (page 43): a
factorial set X is unbalanced if and only if there exists a palindrome
word w such that 0w0 and 1w1 are in X. "Aperiodic" is the negation of
"eventually periodic" (the proof shows that a Sturmian unbalanced word
is eventually periodic).

**Theorem 2.1.5** (page 43). Let x be an infinite word. The following
conditions are equivalent.
  (i) x is Sturmian,
  (ii) x is balanced and aperiodic.

Printed proof, as read (pages 43–44). If x is aperiodic then
P(x, n) ≥ n + 1 for all n by Theorem 1.3.13 (chapter 1); if x is
balanced then P(x, n) ≤ n + 1 by Proposition 2.1.2; so x is Sturmian.
Conversely, a Sturmian unbalanced word has a palindrome w with 0w0 and
1w1 among its factors (Proposition 2.1.3); with the unique right
special factor of length |w| + 1 the argument shows all factors of
length n of a suitable word of length 2n are "conservative", whence x
is eventually periodic by Proposition 1.3.14 (chapter 1).

## Proof and use

**Read status: claims checked; proof read for its dependencies, not
verified.** The definitions, Propositions 2.1.2–2.1.3 and the theorem
with its proof were read on the page images of chapter file pages
42–44. The proof depends on Theorem 1.3.13 and Proposition 1.3.14 of
chapter 1, held in the chapter 1 file but unread; the chapter's notes
(page 96) attribute the property of balance and Theorem 2.1.5 to Morse and Hedlund (1940),
with an exposition after Coven and Hedlund (1973).

Use. Read as a dichotomy, the theorem says that an infinite balanced
binary word is either Sturmian or eventually periodic, which is the
classification
[[theory/g2_divergence/z/L346_balanced_word_kill/_proof|L346's proof]]
imports at tier 0 with this chapter as its "e.g." carrier and
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]] flags as
a literature import. The proof's clause "skew words are ultimately
periodic" has no counterpart in the chapter's vocabulary: the
eventually periodic balanced words are characterized by rational slope
in Proposition 2.1.11 (page 46), and the balanced non-mechanical word
01^ω of Example 2.1.16 (page 52) is the type Morse–Hedlund call skew
(their Theorem 3.3 on
[[library/morse_hedlund_1940_sturmian_trajectories/theorem_3_3|the 1940 card]]).
Cautions: Lothaire's "Sturmian" is the modern aperiodic sense, whereas
Morse–Hedlund's "Sturmian" is balanced; the theorem is for one-sided
infinite words; the direction (ii) ⇒ (i) rests on Theorem 1.3.13, held
in the chapter 1 file and unread, the complexity theorem whose primary
form is Theorem 7.4 on
[[library/morse_hedlund_1938_symbolic_dynamics/theorem_7_4|the 1938 card]].
