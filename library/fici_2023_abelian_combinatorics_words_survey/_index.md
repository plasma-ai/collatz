---
name: fici_2023_abelian_combinatorics_words_survey
title: "Fici–Puzynina (2023): Abelian combinatorics on words: a survey"
desc: |
  Surveys abelian combinatorics on words: abelian complexity and balance
  (bounded abelian complexity is C-balance, and the aperiodic binary words of
  abelian complexity 2 are the Sturmian words), abelian repetitions and their
  avoidability, abelian periods, and abelian properties of Sturmian words.
  Context for the balanced parity-word stratum on the divergence side.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:41:06Z
updated: 2026-10-15T23:40:39Z
---

# Fici–Puzynina (2023): Abelian combinatorics on words: a survey

[[_index|..]]

[[fici_2023_abelian_combinatorics_words_survey/fici_2023_abelian_combinatorics_words_survey.pdf|fici_2023_abelian_combinatorics_words_survey.pdf]]: ...

***

Fici, Gabriele and Puzynina, Svetlana, Abelian combinatorics on words: a survey.
Comput. Sci. Rev. 47 (2023), Paper No. 100532, 21, DOI
10.1016/j.cosrev.2022.100532. The copy read for this card is arXiv:2207.09937v2
(29 December 2022). The arXiv record (https://arxiv.org/abs/2207.09937, read
2026-10-02) names the Creative Commons Attribution 4.0 license.

This survey gathers the known results and open problems of abelian combinatorics
on words, the theory obtained by replacing equality of factors with abelian
equivalence (equal Parikh vectors). Sections cover abelian complexity and
periodicity, abelian repetitions and antipowers, avoidability of abelian powers
and patterns, abelian periods and borders, abelian properties of Sturmian words,
and variants such as k-abelian, weak abelian, k-binomial equivalence and
additive powers. Theorem 16 records the optimal alphabet sizes for avoiding
abelian powers (p. 12): there is an infinite word over four letters with no
abelian square (Keränen 1992, improving Pleasants's 5 and Evdokimov's 25), an
infinite ternary word with no abelian cube and an infinite binary word with no
abelian fourth power (both Dekking 1979), and these alphabet sizes are optimal.
The survey attributes the origin of abelian avoidance to a question of Erdős
asking whether an infinite word with no abelian square factor exists. The
survey also notes that four-letter abelian-square-free words grow exponentially
in number. The additive-powers subsection covers the related question where
blocks agree in the sum rather than the multiset of their letters.

Source: <https://arxiv.org/abs/2207.09937v2>.

**Results.**

- Theorem 16: Optimal alphabet sizes for abelian avoidance: 4 letters suffice
  (and are needed) for abelian-square-free infinite words, 3 for
  abelian-cube-free, 2 for abelian-4-power-free.
- Table 1 / Section 5.1: Comparison of minimal alphabet sizes for ordinary
  versus abelian powers: squares 3 vs 4, cubes 2 vs 3, 4-powers 2 vs 2.
- Section 5.1 (Keränen's word): Explicit 85-uniform substitution on four letters
  whose fixed point contains no abelian square, plus the note that over four
  letters the count of abelian-square-free words grows exponentially with the
  length.
- Theorem 7 (cited, p. 10): A word of bounded abelian complexity contains
  abelian $k$-powers for every $k>1$; hence, as Section 5.1 notes, a word
  avoiding abelian powers must have unbounded abelian complexity.
- Section 8.4: Additive k-powers, where consecutive equal-length blocks have
  equal letter sums rather than equal Parikh vectors, and the avoidability
  results known for them.

## Bears on

**Bears on.** Context, not a consumed result.
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]] proves
that no divergent orbit of the 3x+1 map has a 1-balanced parity word,
importing the classical balanced-word classification that the library reads in
[[morse_hedlund_1940_sturmian_trajectories/_index|Morse–Hedlund (1940)]] and
[[lothaire_2002_algebraic_combinatorics_words/_index|Lothaire (2002), chapter 2]],
and leaves the fence that a divergent parity word must violate 1-balance
infinitely often. Section 3.1 of the survey restates that classification in
terms of abelian complexity, the number of Parikh vectors among the factors of
each length: Theorem 4, after Coven and Hedlund, says that an aperiodic binary
word is Sturmian exactly when its abelian complexity is 2 at every length, and
Proposition 3 says that a word has bounded abelian complexity exactly when it
is $C$-balanced for some $C$. The $C$-balanced words with $C\ge2$ are thus the
strata just above the one L346 closes, and Section 7 collects the abelian
powers, periods and returns of Sturmian words. The survey says nothing about
parity words or Collatz orbits. The steering word of
[[stephan_2026_steering_word_complexity/_index|Stephan (2026)]] has
superlinear factor complexity; since abelian complexity never exceeds factor
complexity (Section 3.1), that floor gives no bound on its abelian complexity,
and the survey does not treat the word. No claim or lead cites the source.
