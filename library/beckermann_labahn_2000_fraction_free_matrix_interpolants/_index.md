---
name: beckermann_labahn_2000_fraction_free_matrix_interpolants
title: "Beckermann–Labahn (2000): fraction-free matrix interpolation"
desc: |
  Exact algorithms for matrix rational interpolation and matrix gcds.
  A prospective source for primitive order-basis constructions; no
  coefficient-height bound for the Collatz selector is imported.
tags: []
sources: []
license: reserved
created: 2026-10-20T00:00:00Z
updated: 2026-11-29T09:40:00Z
---

# Beckermann–Labahn (2000): fraction-free matrix interpolation

[[_index|..]]

***

## Source and access

Bernhard Beckermann and George Labahn, *Fraction-Free Computation of
Matrix Rational Interpolants and Matrix GCDs*, SIAM Journal on Matrix
Analysis and Applications **22** (2000), no. 1, 114–144.
The inspected edition is the 31-page journal article served by
[Labahn's author page](https://cs.uwaterloo.ca/~glabahn/Papers/exact.pdf).
The PDF's first page identifies the journal, volume and page range
and records electronic publication on May 31, 2000. Printed page p
is PDF page p−113, counting PDF pages from one.

The first page, inspected on 2026-10-20, gives copyright to the
Society for Industrial and Applied Mathematics for 2000. No open
redistribution license is stated there. The recorded term is `reserved`.

No file of this source is held: no license on record permits its
redistribution, and the card cites the edition named above.

## Digest and reading status

The abstract describes exact algorithms for matrix rational
interpolation and one-sided matrix greatest common divisors, using
fraction-free arithmetic and structured linear systems to control
intermediate coefficient growth.

**Read status: claims checked, selected scope.** Displays (3.2) and
(3.3) on printed page 120, Lemma 5.3 on page 126, and Theorem 6.2 with
its proof on pages 131 and 132 were compared with page images on
2026-11-29. Display (3.2) writes the solution of the interpolation
system that Cramer's rule gives, whose coefficients are determinants
and lie in the integral domain. Display (3.3) is Hadamard's inequality,
quoted there to bound the size of such a solution. Lemma 5.3 lists five
equivalent conditions at a multi-index, among them that the point is
paranormal and that a solution of the stated type is unique up to a
rational factor. The proof of Theorem 6.2 bounds the size of the
coefficients of the system of order k by `O(k kappa)`, from the
determinantal representation and (3.3). The proofs on these pages were
read and are not recorded as verified. The bibliographic page and the
abstract were also read. The prospective consumer below needs Table 2,
Definitions 2.1 and 7.1, and Theorems 7.2–7.3; those statements and
their proofs have not been checked for this card. No theorem from the
paper is imported.

[[../wiki/theory/g1_tower/L13486_consecutive_convergent_criterion/_index|L13486 names displays (3.2) and (3.3) as the standard determinantal form of a Padé solution and its size bound]];
it proves what it uses and imports nothing.

## Prospective use

The
[[../wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/modular_fiber_count|modular
selector's order-basis question]] requires primitive integral
normalization together with a coefficient-height bound and escape
modulo 5 or 23. The source is proposed for the construction and
normalization step. A degree bound or an efficient exact algorithm
alone would not discharge that consumer's exponential height budget.
