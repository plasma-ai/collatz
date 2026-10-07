---
name: evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/theorem_1_1
title: 'Theorem 1.1: a uniform count for nondegenerate solutions'
desc: |
  The Evertse-Schlickewei-Schmidt bound exp((6n)^(3n)(r+1)) for nondegenerate
  solutions in a rank-r multiplicative group, uniform in the coefficients. A
  checked statement imported as published; no bound on heights or solution
  locations is asserted.
tags: []
sources:
- J.-H. Evertse, H. P. Schlickewei, and W. M. Schmidt, Linear equations in variables
  which lie in a multiplicative group, Ann. of Math. 155 (2002), 807-836, Theorem
  1.1 (page 2 of the held author preprint).
created: 2026-09-05T00:36:37Z
updated: 2026-10-07T07:08:31Z
---

# Theorem 1.1: a uniform count for nondegenerate solutions

[[evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|Source digest]]

***

## Statement

Let `K` be an algebraically closed field of characteristic zero,
`n >= 1`, and `Gamma <= (K^*)^n` a subgroup of finite rank `r`.
Fix nonzero coefficients `a_1, ..., a_n` in `K`. A solution
`x = (x_1, ..., x_n)` in `Gamma` of

    a_1 x_1 + ... + a_n x_n = 1

is nondegenerate if every nonempty left-hand subsum is nonzero: for
every nonempty `I` contained in `{1, ..., n}`,
`sum_{i in I} a_i x_i != 0`.

The number of nondegenerate solutions is at most

    A(n, r) = exp((6n)^(3n) * (r + 1)).

The bound is uniform in the coefficients. It bounds the number of
solutions, not their heights, an onset index, a last solution, or the
location of any exceptional solution.

## Proof and read status

**Read status: claims checked; proof not verified.** The source statement
is Theorem 1.1 on page 2 of the held author preprint (PDF page 2; the
copy carries no journal pagination, and the published page was not
checked), together with its preceding definitions and following
coefficient-uniformity paragraph.
The published proof is in the
[[evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group.pdf|held source]];
it is imported, not re-proved in this repository.

[[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611's primary
transcription and seam audit]] records the source it read and the
independently checked statement transcription. Its primary-source
nondegeneracy convention resolves a typographical index-set error in a
secondary carrier; the primary's `{1, ..., n}` convention is used here.
Verification of L611's import and specialization does not amount to
verification of the published theorem's proof.

## Corpus use

[[../wiki/theory/g1_tower/L611_ess_uniform_count_import_row/_index|L611]] retains
the endpoint-bridge specialization and the distinct Evertse-Gyory
coefficient-uniform precursor. A consumer must establish its group rank,
nondegeneracy, and injection into the solution set before using this count.
