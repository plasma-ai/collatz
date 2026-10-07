---
name: morse_hedlund_1940_sturmian_trajectories/theorem_3_7
title: "Theorem 3.7: one set of n + 1 n-chains per irrational frequency"
desc: |
  Theorem 3.7 (page 12): two irrational Sturmian trajectories of the
  same frequency share, for each positive integer n, one set of
  n-chains with exactly n + 1 members; the chain form of "one factor set
  per irrational angle" and of complexity n + 1.
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-10-07T07:21:33Z
---

# Theorem 3.7: one set of n + 1 n-chains per irrational frequency

[[morse_hedlund_1940_sturmian_trajectories/_index|Source digest]]

***

## Statement

Setting (pages 3–12). Cell-series, n-chains, b-lengths and the
comparison Condition C are as on page 3; the frequency α = lim b_n/n as
in Theorem 2.2 (page 4); Sturmian series with irrational frequency are
termed irrational (page 8). Two chains are identical if their cells
agree in order (page 3). Lemma 3.3 (page 11): for a fixed constant
α ≥ 0, the Sturmian chains satisfying (2.11)′ {respectively (2.11)″}
include at most n + 1 different n-chains. Theorem 3.2 (page 8): the
b-lengths of an irrational Sturmian series with frequency α satisfy
nα − 1 < b_n < nα + 1 (3.6).

**Theorem 3.7** (page 12). If two irrational Sturmian trajectories have
the same frequency, then for each positive integer n they have the same
set of n-chains, and that set has exactly n + 1 members.

Printed proof, as read (page 12): since neither trajectory is periodic,
each contains at least n + 1 different n-chains for each n (the lower
bound invoked from SD § 7 in the proof of Theorem 3.5, page 11); both
satisfy (3.6) and hence (2.11)′, so by Lemma 3.3 the totality of their
n-chains cannot consist of more than n + 1 different n-chains; hence
they contain the same n + 1 different n-chains.

Companions. Theorem 3.5 (page 11): a periodic Sturmian series or beam
with frequency q/p, (q, p) = 1, contains n + 1 different n-chains if
0 < n < p and p different n-chains if n ≥ p. Theorem 3.6 (page 12): a
skew Sturmian series contains n + 1 different n-chains for every
positive integer n. The proof of Theorem 7.2 (page 24) passes from
chains to blocks: two irrational Sturmian trajectories of the same
frequency "contain the same chains and hence the same blocks", so
their permutation numbers (SD § 6) coincide.

## Proof and use

**Read status: claims checked; proof read for its dependencies, not
verified.** The statement and its printed proof (page 12), Lemma 3.3
and Theorem 3.5 (page 11), Theorem 3.2 (page 8) and the passage of page
24 were read on the page images of the held archive.org copy. Lemma 3.3
rests on Condition A and Lemma 3.2 (pages 10–11), read on the text
layer; the lower bound "at least n + 1 different n-chains" for
non-periodic sequences is not proved in this paper but taken from
SD § 7, carded as Theorem 7.4 on
[[morse_hedlund_1938_symbolic_dynamics/theorem_7_4|the SD card]].

Use. In the corpus's words: all mechanical words of a fixed irrational
angle share one factor set, the clause
[[../wiki/theory/g2_divergence/z/L583_canonical_word_values_form_all_scale/_index|L583]]
and
[[../wiki/theory/g2_divergence/z/L584_canonical_word_values_form_all_scale/_index|L584]]
state before their recurrence window, and the complexity n + 1 that
[[../wiki/theory/g2_divergence/z/L346_balanced_word_kill/lemma_package|L346's lemma package]]
folds into "Sturmian = 1-balanced aperiodic = mechanical with irrational
alpha". The textbook form is Proposition 2.1.18(1) of
[[lothaire_2002_algebraic_combinatorics_words/_index|Lothaire (2002)]].
Cautions: the count is of n-chains (cells), not of symbol blocks; page
24 passes to blocks only as far as "the same chains and hence the same
blocks", so two irrational Sturmian trajectories of the same frequency
have the same permutation number P(n) (SD § 6, the number of different
n-blocks) — the paper prints no count n + 1 of n-blocks, whose printed
form is Theorem 2.1.5 of
[[lothaire_2002_algebraic_combinatorics_words/theorem_2_1_5|Lothaire (2002)]]
(balanced aperiodic ⇒ P(n) = n + 1); and the statement is for
two-sided trajectories.
