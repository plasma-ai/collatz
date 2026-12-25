---
name: freund_2026_ordinary_collatz_trajectories/ray
title: "RAY and the sparse parity criterion"
desc: |
  Positive weights count misses or escaping paths.
tags: []
sources: []
created: 2026-12-24T17:58:12Z
updated: 2026-12-24T17:58:12Z
---

# RAY and the sparse parity criterion

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** [RAY, (1)–(3)](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/noether/RAY.md#L1-L74)
and [the restricted test](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/STATUS.md#L42-L62).

Write $M_n(k)=\sum_{1\le x\le2^n,\ J_n(x)=k}1/x$, with $J_n$
counting odd inputs. For $k_n=\beta n+O(1)$ use the misses if
$1/2<\beta<\log_{10/3}2$, or escaping starts for $\beta=\log_3 2$.
Let $D$ be the logarithmic density of the selected set.
The weighted mean of $M_n(k_n)$, with multiplier $\beta-1/2$,
plus $\sum_{r\ge\beta N}M_N(r)/N$, tends to $D\ln(4/3)/2$.
The lower limit of the single count is at least a positive
absolute constant times $D$. The argument continues the fair
binomial kernels beyond the last date. The estimate retains the
terminal tail and does not show it is $o(N)$ before division.

The [crossing argument](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/noether/RAY.md#L164-L182)
is used for the [square criterion](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/noether/RAY.md#L195-L211).
Under the central first-arrival bound, for $k=63m^2$ at
$n=112m^2$ a miss forces positive mass at
all sufficiently large $m$, even with the restrictions in
the linked guide. One may require $T^{F(m)}x>2$ for any
nonnegative integer function $F$. The proof appends the
avoiding path to disjoint first visits of nearby lengths.
