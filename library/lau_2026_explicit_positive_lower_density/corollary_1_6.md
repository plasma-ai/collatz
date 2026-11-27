---
name: lau_2026_explicit_positive_lower_density/corollary_1_6
title: 'Corollary 1.6: density-one convergence would imply the conjecture'
desc: |
  If the starts n <= X that reach 1 have density tending to one, every
  positive integer reaches 1: a failing start would pass a value t with
  3 not dividing t, whose predecessors have positive density by Theorem 1.3.
tags: []
sources:
- Kenny Lau, Explicit positive lower density for the Collatz Conjecture,
  Hexagon preprint hexagon:2610.00249, version 2, Corollary 1.6 and its
  proof.
created: 2026-11-02T19:52:09Z
updated: 2026-11-25T14:39:13Z
---

# Corollary 1.6: density-one convergence would imply the conjecture

[[lau_2026_explicit_positive_lower_density/_index|Source digest]]

***

## Statement

With the ordinary map of
[[lau_2026_explicit_positive_lower_density/corollary_1_2|Corollary 1.2]]: if
the proportion of the integers 1 ≤ n ≤ X whose orbit reaches 1 tends to one
as X → ∞, then every positive integer reaches 1 (page 2).

## Proof and read status

The proof on page 2 takes a start t that does not reach 1. Its orbit takes an
odd step, after which no value is divisible by 3, so it passes a value t' with
3 ∤ t'; by [[lau_2026_explicit_positive_lower_density/theorem_1_3|Theorem 1.3]]
a positive density of starts reach t', and none of them reaches 1. Claims
checked against the print.

## Scope

The corollary assumes convergence on a set of natural density one, a stronger
premise than the upper density one of
[[mazur_2026_positive_lower_density_predecessors/corollary_1_2|Mazur's
predecessor-density corollary]], and it states no constants. Theorem 1.3, if
correct, makes it quantitative, a consequence the paper does not state: if
some start fails to reach 1 and t' is a value on its orbit with 3 ∤ t', then
for every N at least
⌊t'^(−25/11) N/D_A⌋ odd n < N fail as well, so the same argument also gives the
upper-density form. The hypothesis, convergence on a set of density one, is
open, and the corollary states that a proof of it would prove the conjecture;
the corollary relocates the problem rather than reducing it.

## Corpus use

[[../wiki/research/frontiers|The frontier map's positive-density section]]
records Mazur's form of this dichotomy as a criterion and no progress on
either horn; this version assumes natural density one, and explicit constants
come only through Theorem 1.3, as the Scope section derives.
