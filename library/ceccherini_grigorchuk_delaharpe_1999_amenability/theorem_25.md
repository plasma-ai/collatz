---
name: ceccherini_grigorchuk_delaharpe_1999_amenability/theorem_25
title: "Theorem 25: amenability is equivalent to the Følner condition"
desc: |
  Theorem 25 (arXiv page 15): a pseudogroup of transformations is amenable
  if and only if it satisfies the Følner condition of Definition 23 -- for
  every finite R in G and epsilon > 0 a finite non-empty F in X with
  |boundary_R F| < epsilon |F|.
tags: []
sources: []
created: 2026-09-09T17:52:13Z
updated: 2026-10-07T09:21:15Z
---

# Theorem 25: amenability is equivalent to the Følner condition

[[ceccherini_grigorchuk_delaharpe_1999_amenability/_index|Source digest]]

***

## Statement

Setting (page 15 of the arXiv copy; pseudogroups and amenability as on
[[ceccherini_grigorchuk_delaharpe_1999_amenability/theorem_7|the
Theorem 7 page]]). For a pseudogroup of transformations (G, X), a subset
R of G and a subset A of X, the R-boundary of A is the set

    boundary_R A = { x in X \ A : there exists rho in R ∪ R^{-1} such that
                     x in alpha(rho) and rho(x) in A }.

Definition 23. The pseudogroup (G, X) satisfies the Følner condition when
every finite subset R of G and every real epsilon > 0 admit a finite
non-empty subset F = F(R, epsilon) of X whose R-boundary is small relative
to F: |boundary_R F| < epsilon |F|, with |F| the cardinality of F.

Theorem 25. A pseudogroup of transformations (G, X) is amenable exactly
when it satisfies the Følner condition of Definition 23.

## Proof and use

**Read status: claims checked; proof not verified.** Definition 23 and
the theorem were read on the page image of page 15 of arXiv:1603.04212v1
(identified on the source digest), together with the openings of the two proof
items: Item 26 (pages 16–17) proves that the Følner condition gives an invariant
mean, as a weak-star cluster point in the compact space of means of the counting
means mu_F(A) = |A ∩ F| / |F| indexed by the pairs (R, epsilon); Item 36 (page
21) proves the converse by contraposition, first for the pseudogroup of bounded
perturbations of the identity on a metric space through Theorem 32 and then in
general through the metric d_R and Remark 6 (ii). Neither proof was read beyond
its opening, and Theorem 32 and the Hall–Rado theorem (Theorem 35) behind it
were not read. The paper notes (pages 15–16) that Følner's 1955 theorem, its
Namioka simplification and Rosenblatt's extension to group actions use
functional-analytic techniques, while its own proof does not.

In the corpus,
[[../wiki/research/spine_potential/no_nontrivial_t_cycles_l526/leads/tight_groupoid_localization/_index|L526's
tight_groupoid_localization lead]] cites the theorem as the statement
that an invariant mean for the Collatz germ pseudogroup is equivalent to
the Følner condition, the word-level amenability fence its GGT grave
wanted from an Ore group of fractions. Cautions: the pseudogroup must be
one in the sense of Definition 1 (closure under restriction to arbitrary
subsets and finite gluing), the finite sets R range over the whole
pseudogroup, not only over generators, and the boundary counts points
moved into F by R and its inverses. No claim consumes the theorem.
