---
name: vasilyev_2026_real_steps/corollary_3_2
title: "Corollary 3.2. Equal widths"
desc: |
  The decisions form a fair independent sequence on finite windows of a specified length.
tags: []
sources: []
created: 2026-12-24T22:55:16Z
updated: 2026-12-24T22:55:16Z
---

# Corollary 3.2. Equal widths

[[vasilyev_2026_real_steps/_index|Source digest]]

***

## Statement and proof

With the step map of [[vasilyev_2026_real_steps/lemma_2_2|Lemma 2.2]],
suppose $A+1/2$ modulo one is the complement of $A$.
If the start is uniform in $[r,r+2^T P)$ with $r\ge0$ and
$T$ a nonnegative integer, the first $T+1$ decisions are
independent fair bits. See Theorem 3.1 and Corollary 3.2
on [p. 4](https://arxiv.org/pdf/2612.13882v1#page=4).

Theorem 3.1 supplies a fresh fair carry at each of the
first $T$ steps, independent of the initial fractional
part. The two possible next fractional parts differ by
one half. Hence exactly one carry gives an up step.

## Use

For the pair $y,3y$ in the map of Inselmann, one can
keep the initial rounding error as well. Conditioning on
the past of the lower point then determines whether the
two decisions will differ before the next bit is tossed.
