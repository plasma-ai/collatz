---
name: freund_2026_ordinary_collatz_trajectories/clock
title: "Collision probabilities with both durations"
desc: |
  An offset collision with equal durations has an extra factor
  of order the inverse square root of the depth.
tags: []
sources: []
created: 2026-12-24T19:02:43Z
updated: 2026-12-24T19:02:43Z
---

# Collision probabilities with both durations

[[freund_2026_ordinary_collatz_trajectories/_index|Source digest]]

***

**Read status: claims checked.** Use two independent lists
of $n$ gaps with probabilities $P(g)=2^{-g}$. Let $C_n$
mean that their offsets agree modulo $3^n$. Write $s,s'$
for their respective sums. [CLOCK, (1)–(2)](https://github.com/GettysburgResearch/collatz/blob/f5fd2bf15543c05146dcfd4d0561eea82cfcb07b/research/ordinary-rigidity-20261212/pressure/CLOCK.md#L1-L29)
gives constants $\mathcal D>0,C_0,C_1$ such that
$$
\begin{aligned}
 3^n P(C_n)&=\mathcal D n+C_1+O_A(n^{-A}),\\
 3^n P(C_n,\ s=s')&=\mathcal D\sqrt{n/(2\pi)}+C_0+O(n^{-1/2})
\end{aligned}
$$
for every fixed $A>0$. With $Q(g)=3P(g)^2$, the second
left side is the expected number of words in the class of
a $Q$ word, including the word itself. Class membership
requires both the same offset residue and the same sum.

The discrepancy after adding one gap to each list past the
first unequal gaps has absolute moments of every order.
The proof uses [[freund_2026_ordinary_collatz_trajectories/split|SPLIT]] for the integrated products
and a last-digit estimate that retains the sum. The slope
also occurs in [Freund's earlier result](https://github.com/GettysburgResearch/collatz/blob/4f33ecc2de6f0ccf605a68c28da5abea0348e47b/research/astra-nine-hour-20261128/escape/phase9/EXACT_COLLISION_ENERGY_SLOPE.md).
The joint approximation with the common word included is
proved in the article.
