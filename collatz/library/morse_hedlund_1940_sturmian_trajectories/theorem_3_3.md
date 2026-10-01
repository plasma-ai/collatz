---
name: library/morse_hedlund_1940_sturmian_trajectories/theorem_3_3
title: "Theorem 3.3: the structure of a skew Sturmian series"
desc: |
  Theorem 3.3 (page 9): a skew Sturmian series (rational frequency
  q/p, not periodic) has cell-period p on the beam following the initial
  cell and on the beam preceding the final cell of its critical p-chain;
  the printed form of "skew words are ultimately periodic", for two-sided
  cell-series.
tags: []
sources: []
created: 2026-09-09T20:49:41Z
updated: 2026-09-09T20:49:41Z
---

# Theorem 3.3: the structure of a skew Sturmian series

[[library/morse_hedlund_1940_sturmian_trajectories/_index|Source digest]]

***

## Statement

Setting (pages 3–9). A cell-series is a two-sided sequence
⋯aB_{−1}aB_0aB_1a⋯ whose cells B_n are finite, possibly empty, blocks
of b's; it is Sturmian if the b-lengths of any two of its n-chains
differ by at most one (Condition C, page 3), and it has the frequency
α = lim b_n/n (Theorem 2.2, page 4). It has *cell-period* p if
B_{i+p} = B_i for each admissible i (3.4, page 7). "Sturmian series
which have rational frequencies but which are not periodic will be
termed *skew*" (page 8). An n-chain of a Sturmian series T whose
b-length is the maximum or minimum among b-lengths of n-chains of T is
of *max* or *min type*; a cell B_r is of max or min type if the chain
aB_r a is (page 9). By Lemma 3.1, in any skew Sturmian series T with
frequency q/p there exists one and only one p-chain whose b-length is
different from q; it is called the *critical chain* of T (page 9).

**Theorem 3.3** (page 9). Let T be a skew Sturmian series with critical
p-chain C. The beam following (preceding) the initial (final) cell of
C has the cell-period p. The initial cell B of C is identical with the
final cell of C while the cells immediately preceding and following C
are identical and opposite in type to B.

Companions read with it. Theorem 3.1 (page 7): a periodic Sturmian
series or beam with rational frequency q/p, (q, p) = 1, has the minimum
cell-period p. Theorem 3.2 (page 8): an irrational Sturmian series has
b-lengths nα − 1 < b_n < nα + 1 (3.6) taking both integral values for
each n. Theorem 6.3 (page 20): a non-periodic Sturmian beam (one-sided)
with rational frequency admits a unique Sturmian continuation, which by
its proof is one of the skew mechanical series S(m, α), S′(m, α).
Theorem 7.1 (page 22) transfers these statements from cell-series to
the symbol sequences satisfying Condition S.

## Proof and use

**Read status: claims checked; proof not read.** The definitions and
Theorem 3.3 were read on the page images of pages 3, 4, 7, 8 and 9 of
the held archive.org copy, and Theorems 6.3 and 7.1 on pages 20 and 22.
The proof (page 9, from Lemma 3.1 on page 6 read on the text layer) was
not verified.

Use. Together with Theorem 3.1 and Theorem 3.2 the theorem is the
paper's trichotomy of balanced two-symbol sequences: irrational
frequency (aperiodic, the corpus's Sturmian words), rational frequency
and periodic, or rational frequency and skew — periodic to the right of
the initial cell of the critical chain and to the left of its final
cell, hence eventually periodic in both directions. In the symbol
sequence (Theorem 7.1) the same holds block by block.
[[theory/g2_divergence/z/L346_balanced_word_kill/_proof|L346's proof]]
imports "An infinite balanced binary word is either ultimately periodic
or Sturmian (classical classification, Morse–Hedlund / Coven–Hedlund;
skew words are ultimately periodic)" at tier 0, and
[[theory/g2_divergence/z/L346_balanced_word_kill/_index|L346]] flags
the same import; for a one-sided word the paper's forms are Theorems
6.2–6.4 on beams (pages 20–21), and the textbook form is Theorem 2.1.5
on
[[library/lothaire_2002_algebraic_combinatorics_words/theorem_2_1_5|the Lothaire card]].

Cautions. The word "skew" is this paper's (page 8); Lothaire's chapter
2 does not use it, and Coven–Hedlund (1973), also named by L346, is not
held. The statements are for two-sided series; "ultimately periodic"
for a one-sided word is the beam case. The paper's "Sturmian" is the
balanced class including the skew and periodic types.
