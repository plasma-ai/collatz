---
name: sun_1995_covering_integers_arithmetic_sequences
title: "Sun (1995): Covering the integers by arithmetic sequences"
desc: |
  A finite system of k arithmetic sequences with real terms covers every
  integer at least m times exactly when it does so on 2^k consecutive
  integers, or when root-of-unity identities hold, with consequences for exact
  m-covers. Context for residue-class partitions in Kourovka 21.74 and L568's
  congruence-cover route.
tags: []
sources: []
license: LicenseRef-CC-BY
created: 2026-09-06T00:33:40Z
updated: 2026-10-15T23:40:39Z
---

# Sun (1995): Covering the integers by arithmetic sequences

[[_index|..]]

[[sun_1995_covering_integers_arithmetic_sequences/sun_1995_covering_integers_arithmetic_sequences.pdf|sun_1995_covering_integers_arithmetic_sequences.pdf]]: ...

***

Zhi-Wei Sun, *Covering the integers by arithmetic sequences*, Acta Arithmetica
**72** (1995), no. 2, 109–129,
[IMPAN entry](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/72/2/108569/covering-the-integers-by-arithmetic-sequences),
[DOI](https://doi.org/10.4064/aa-72-2-109-129).

The Markdown reading copy beside the PDF records the real-sequence
conventions, the finite-block threshold stated in the introduction, and the
full displayed statement of Theorem 1. The source statements are recorded
without a complete proof reconstruction or independent proof review.

The retained [ICM mirror PDF](sun_1995_covering_integers_arithmetic_sequences.pdf)
has 21 pages and carries the journal's printed pages 109–129. Its first and
Theorem 1 pages identify the article and pagination; the PDF metadata identifies
a TeX/pdfTeX production, so the version is cited as this exact
journal-paginated mirror copy. The file's text layer carries no copyright or
license line; the publisher's record labels the PDF download "Pobierz zgodnie z
CC-BY", which the English site renders "Free download under CC-BY license",
naming no version or license URL
(https://www.impan.pl/get/doi/10.4064/aa-72-2-109-129, read 2026-10-02).

## Bears on

**Bears on.** Context and a possible technique, not a consumed result.
[[../wiki/problems/class_transposition_groups/kourovka_21_74_ct_decidability/_index|Kourovka 21.74]]
asks in part (a) whether it is decidable that an element of CT(Z) permutes a
nontrivial partition of Z into residue classes, and a finite such partition is
an exact cover in this paper's sense.
[[../wiki/research/g2_divergence/coset_minimum_reduction_l568/routes/nonlift_congruence_cover/_index|L568's non-lift congruence-cover route]]
licenses anchors by residue classes modulo a certified divisor of the period,
records partitions of the full period at multiplicity one and a sub-covering
design with an exact count per window, and poses a rung-uniform cover theorem.
Theorem 1 is a finite test of $m$-fold covering: a system of $k$ arithmetic
sequences $\alpha_s+\beta_s\mathbb Z$ is an $m$-cover of $\mathbb Z$ exactly
when it covers $|S|$ consecutive integers at least $m$ times, $S$ the set of
fractional parts of the subset sums of the $1/\beta_s$, so that $|S|\le2^k$,
and exactly when a finite system of root-of-unity identities holds. For a
design that mixes moduli this would certify a cover from a block of at most
$2^k$ consecutive offsets rather than a full period. The paper says nothing
about class transpositions; its complexity remark (Section 5) recalls that
deciding whether a given system of residue classes leaves an integer uncovered
is NP-complete, while part (a) asks whether some partition is permuted, and
for residue classes one period already decides whether a given system covers.
The route's recorded designs use the classes of one modulus, where covering is
a check of that modulus's classes. No claim or lead cites the source.
