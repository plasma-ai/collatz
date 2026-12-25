---
name: inselmann_2024_real_collatz/conjecture_1_4
title: "Conjecture 1.4. Sharp lower limit"
desc: |
  The lower limit should equal three quarters almost everywhere above that value.
tags: []
sources: []
created: 2026-12-24T22:55:16Z
updated: 2026-12-24T22:55:16Z
---

# Conjecture 1.4. Sharp lower limit

[[inselmann_2024_real_collatz/_index|Source digest]]

***

## Statement and context

On the positive reals choose the nearest integer $[x]$,
rounding ties down. Set $F(x)=3^{[x]\bmod 2}x/2$. The
conjecture on [p. 3](https://arxiv.org/pdf/2401.17241v1#page=3)
asks whether
$$
                  \liminf_{n\to\infty}F^n(x)=3/4
$$
for Lebesgue almost every $x>3/4$. Theorem 1.2 gives an
unspecified finite upper bound almost everywhere. Theorem
1.3 gives the conjectured equality on a comeager set.

## Use

The lower endpoint is forced by the invariant interval
of [[inselmann_2024_real_collatz/proposition_2_1|Proposition 2.1]].
It suffices to prove almost sure entry. The graph question
also requires control of infinite pasts.
