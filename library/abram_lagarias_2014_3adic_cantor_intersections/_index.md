---
name: abram_lagarias_2014_3adic_cantor_intersections
title: "Abram–Lagarias (2014): Intersections of multiplicative translates of 3-adic Cantor sets"
desc: |
  Finite automata and Perron eigenvalues for intersections of multiplicative 3-adic Cantor translates.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-10-07T13:04:15Z
---

# Abram–Lagarias (2014): Intersections of multiplicative translates of 3-adic Cantor sets

[[_index|..]]

[[abram_lagarias_2014_3adic_cantor_intersections/abram_lagarias_2014_3adic_cantor_intersections.pdf|abram_lagarias_2014_3adic_cantor_intersections.pdf]]: ...

[[abram_lagarias_2014_3adic_cantor_intersections/theorem_1_6|theorem_1_6]]: Theorem 1.6 constructs finite presentations and computes their 3-adic Hausdorff dimensions.

***

## Source and access

William C. Abram and Jeffrey C. Lagarias, *Intersections of multiplicative
translates of 3-adic Cantor sets*, Journal of Fractal Geometry 1 (2014),
349–390. Inspected version: [arXiv:1308.3133v1](https://arxiv.org/abs/1308.3133v1),
14 August 2013, 31 pages.
The inspected version is retained unchanged. Held as
[abram_lagarias_2014_3adic_cantor_intersections.pdf](abram_lagarias_2014_3adic_cantor_intersections.pdf):
372,071 bytes. The arXiv record names arXiv's non-exclusive distribution license
(arXiv:1308.3133), every other right reserved.

## Digest and reading status

This paper converts simultaneous ternary digit restrictions into finite
symbolic presentations. The basic set consists of 3-adic integers with
only digits 0 and 1. Intersecting it with inverse multiplicative translates
asks that both a number and several specified integer multiples satisfy
that same restriction. These conditions are natural carry constraints:
multiplication must propagate digits without ever producing a forbidden
output digit.

Theorem 1.6 supplies a terminating construction for every finite increasing
list of positive integer multipliers. Its output is a labeled directed graph
with a marked initial vertex, right-resolving labels, and every vertex
reachable from the initial vertex. A bound on the number of vertices makes
the finite nature explicit. The Hausdorff dimension is the logarithm, to base
3, of the adjacency matrix's Perron eigenvalue. This is a computable
invariant of the specified finite intersection, not a uniform estimate
for all lists of multipliers.

For Collatz, the main value is a model for a finite carry automaton whose
states retain enough arithmetic information to impose several integrality
conditions simultaneously. A proposed translation must specify the
multipliers and prove that the allowed paths coincide with the intended
constraint set. Once such an interface is available, graph reachability and
spectral radius offer concrete calculations. But the paper's multiplication
maps do not include the affine addition in a Collatz step, and a new
construction would be needed for that feature.

The motivation through exceptional doubling orbits also supplies a useful
limit on the method: dimensions of finite intersections do not by themselves
settle an infinite family of conditions, and even a dimension-zero set may
contain a designated integer. Thus this source supports exact finite models
while leaving the growing-family and arithmetic-point questions explicit.

**Read status: claims checked.** Definition of the digit set and Theorem 1.6,
including both clauses on preprint page 7. Proof and algorithm correctness
not independently verified.

## Extracted result

- [[abram_lagarias_2014_3adic_cantor_intersections/theorem_1_6|Theorem 1.6: finite presentation and dimension]].
