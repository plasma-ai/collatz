---
name: garcia_labiad_2026_quantitative_limit_laws/theorem_1_1
title: "Theorem 1.1. Counts and ratios"
desc: |
  The normalized full and pruned counts converge almost everywhere and in second norm.
tags: []
sources: []
created: 2026-12-24T21:52:55Z
updated: 2026-12-24T21:52:55Z
---

# Theorem 1.1. Counts and ratios

[[garcia_labiad_2026_quantitative_limit_laws/_index|Source digest]]

***

Use $a=0$ for shortcut time and $a=1$ for ordinary time from
an even root. Let $T_N$ count all inverse paths of length $N$,
including returns. Let $T_N^{\mathrm{live}}$ count those ending
prime to three. Give the ternary root $x$ additive Haar law.
Let $0<z<1$ solve $3(1-z)=z^{1+a}$. For independent gaps of
law $(1-z)z^{j-1}$, $j\ge1$, let $S_i$ be the successive sums
and $F$ the density of $\sum_{i\ge1}2^{a-S_i}3^{i-1}$.

Theorem 1.1 on p. 2 gives, almost surely and in $L^2$,

$$
 z^N T_N\longrightarrow c_a F,\qquad
 z^N T_N^{\mathrm{live}}\longrightarrow (2/3)c_a F.
$$

In shortcut time $z=3/4$, $c_0=1$ and the second norm error is
$O(N^{-1/525})$. In ordinary time $z=(\sqrt{21}-3)/2$,
$c_1=1/(z(2-z))$ and the error is $O(N^{-1/8000})$. Both
successive ratios tend to $1/z$ at almost every unit root.
Sections 2–6 estimate the ternary digit bias at a specified
elapsed cost and sum in time order. The question on page 3 about
successive ratios of ordinary first-hit counts at 1 remains open.
