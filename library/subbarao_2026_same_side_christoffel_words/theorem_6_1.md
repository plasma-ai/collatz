---
name: subbarao_2026_same_side_christoffel_words/theorem_6_1
title: "Theorem 6.1, height on a rational grid"
desc: |
  A mixed product of lower words has reduced denominator
  at least an exponential in the longest length divided by a
  linear factor.
tags: []
sources: []
created: 2026-12-24T16:29:01Z
updated: 2026-12-24T17:27:56Z
---

# Theorem 6.1, height on a rational grid

[[subbarao_2026_same_side_christoffel_words/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Report I, pp. 7–9, Theorem 6.1. Under the lower-word hypotheses of
[[subbarao_2026_same_side_christoffel_words/theorem_1_1|Theorem 1.1]], let $L$ be the maximum length
of a primitive block. On the unique rational return of odd reduced
denominator $q$, every site has magnitude at most $12qL^2+2L$.
For $L\ge3$ and $r=\lfloor(L-1)/2\rfloor$,
$$
             2^r\le12q^2L^2+2qL,\qquad
             q\ge 2^{r/2}/(\sqrt{14}\,L).
$$

## Argument

Read positive cycles forward and negative ones backward. At most
one block can have multiplier within $1/(3qL)$ of one. Two
adjacent copies of that block would have entries on the rational
grid either too close to be distinct or equal, forcing their
extreme slope on the whole cycle. The resulting height bound
applies to the starts of equal factors in a longest block.
The [[../wiki/theory/g0_cycles/L15019_mixed_christoffel_words/_index|two-orientation version]]
also gives a stronger asymptotic bound by bounding every
contraction separately.
