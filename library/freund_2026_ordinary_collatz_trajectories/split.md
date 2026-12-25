---
name: freund_2026_ordinary_collatz_trajectories/split
title: "Collisions with unequal first gaps"
desc: |
  Keeping only ordered pairs with different first gaps gives a
  uniform moment of order greater than one.
tags: []
sources: []
created: 2026-12-24T19:02:43Z
updated: 2026-12-24T19:02:43Z
---

# Collisions with unequal first gaps

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** In [SPLIT, (1)](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/SPLIT.md#L1-L30),
the gaps are independent with $P(g)=2^{-g}$ on positive integers.
Stop the offset of [[freund_2026_ordinary_collatz_trajectories/sharp|SHARP]] after $n$ gaps,
reduce modulo $3^n$ and spread uniformly in the residue class.
Let $b_{n,g}$ denote the density of the contribution from first
gap $g$, with integral $2^{-g}$. For some $\epsilon>0$,
$$
 \sup_{n\ge1}\Big\|\sum_{g\ne h} b_{n,g}b_{n,h}\Big\|_{1+\epsilon}
   <\infty .
$$
The same sum including $g=h$ has unbounded first moment.

The proof separates the largest values of $3^i2^{-s_i}$ on
the two paths, where $s_i$ is cumulative duration. Comparable
large values are the critical case. Stopping the prefixes
early limits the number of integer translations compatible
with a late meeting. The record estimates used here draw on
[Weaver, §1](https://rstation.ai/problems/collatz/papers/146/v1).
The article uses a weaker third norm bound with a small
exponent loss. It still gives exponential decay in the
logarithm of the larger record.
