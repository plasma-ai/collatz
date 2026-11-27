---
name: theory/g2_divergence/L8787_formal_growth_infinite_edit_charge/_proof
title: "Formal multiplier growth need not give finite edit charge \u2014 argument"
desc: "Exact argument, scope and controls at author standing."
tags: []
sources: []
created: 2026-10-28T06:49:18Z
updated: 2026-10-28T06:49:18Z
---

# Formal multiplier growth need not give finite edit charge — argument

***

For $k\ge0$ define
$$
p_k=\lfloor\log_2(25\cdot3^k/(k+5)^2)\rfloor,\quad
\delta_k=\lfloor\log_2((k+5)/5)\rfloor,\quad q_k=p_k+\delta_k.
$$
The ratio inside the first logarithm at successive indices is
$3((k+5)/(k+6))^2$, strictly between two and three. Hence the $p$ increments
are one or two, and $p_0=q_0=0$. The lag is nondecreasing, so $q$ is a
pure-zero-insertion clock. Moreover
$3^8((k+5)/(k+13))^2\ge3^8\cdot25/169>2^9$ implies
$p_{k+8}-p_k\ge9$. No nine odd positions are consecutive. Both words
have odd runs of length at most eight and full envelopes at most 24.

The defining floor bounds give
$$
P_X(p_k)\ge(k+5)^2/25,\quad P_Y(q_k)\ge(k+5)/5,\quad
2^{2\delta_k}\le P_X(p_k).
$$
The bounded gaps between odd positions extend the multiplier divergence
to all clocks. However
$$
\frac{2^{p_k}}{3^{k+1}}\le\frac{25}{3(k+5)^2},\qquad
\frac{2^{q_k}}{3^{k+1}}>\frac5{12(k+5)}.
$$
The first series is less than two, by comparison with the integral of
$x^{-2}$, whereas the second diverges harmonically. Since the lag is
nonnegative, their difference is the positive edit charge, also infinite.

No ordinary realization is supplied. This does not refute a literal
positive-carry multiplier-growth consumer: such a consumer presupposes
an ordinary output. A converse finite-height theorem about divergent
ordinary integers cannot be applied to these words without that premise.
