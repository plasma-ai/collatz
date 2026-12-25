---
name: vasilyev_2026_real_steps/lemma_2_2
title: "Lemma 2.2. Order and phase"
desc: |
  Points differing by a power of three keep their relative order, with equality allowed.
tags: []
sources: []
created: 2026-12-24T22:55:16Z
updated: 2026-12-24T22:55:16Z
---

# Lemma 2.2. Order and phase

[[vasilyev_2026_real_steps/_index|Source digest]]

***

## Statement and proof

Fix a period $P>0$ and a finite union $A$ of half-open
intervals in $[0,1)$. The step is $M(x)=3^{d(x)}x/2$ with
$d(x)$ the indicator of $\{x/P\}\in A$. By Lemma 2.2 on
[p. 3](https://arxiv.org/pdf/2612.13882v1#page=3), if
$y=3^j x$ for a nonnegative integer $j$ then
$M^n(y)=3^{j_n}M^n(x)$ with $j_n\ge0$. On $\log_3 x\bmod1$
the induced map subtracts $\log_3 2$. Scaling the initial
point and period together scales the whole orbit.

The proof counts the up steps and observes that $j_n$
changes by at most one, remaining zero after the first
equality.

## Use

For $P=1$ and $A=[1/4,3/4)$ the order property yields a
one-sided test for entry from below a point known to enter
on the same phase. It also gives the boundary in
[[vasilyev_2026_real_steps/proposition_5_3|the alternative to entry]].
