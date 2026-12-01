---
name: inselmann_2024_approximation_collatz_map/theorem_3_7
title: 'Theorem 3.7: the first d log m ordinary steps, with a power saving'
desc: |
  For every eps > 0, all but C N^(1-D) of the m <= N satisfy
  (3/4)^(k/3) m^(1-eps) <= Col^k(m) <= (3/4)^(k/3) m^(1+eps) for every
  0 <= k <= 3 log_2 m/(2 - log_2 3) at once; C and D depend on eps and
  are not explicit. Theorem 1.9 is the same set with density one only.
tags: []
sources:
- Manuel Inselmann, An approximation of the Collatz map and a lower bound
  for the average total stopping time, arXiv:2402.03276, version 3
  (August 13, 2024), Theorem 3.7, Definition 2.6 and Theorem 1.9.
created: 2026-12-01T19:15:27Z
updated: 2026-12-01T19:15:27Z
---

# Theorem 3.7: the first d log m ordinary steps, with a power saving

[[inselmann_2024_approximation_collatz_map/_index|Source digest]]

***

## Statement

`Col(m) = m/2` for even m and `3m + 1` for odd m, on the positive
integers. A set S of positive integers is ∗-dense when there are `C > 0`
and `0 < D <= 1` such that, for every positive integer N, at most
`C N^(1-D)` of the integers `1 <= m <= N` lie outside S (Definition 2.6,
page 8). For every ε > 0 the set

    { m >= 1 : (3/4)^(k/3) m^(1-ε) <= Col^k(m) <= (3/4)^(k/3) m^(1+ε)
               for every integer 0 <= k <= 3 log_2 m/(2 - log_2 3) }      (1)

is ∗-dense (Theorem 3.7, page 28, which prints the factor as the k-th
power of the cube root of 3/4). The two bounds hold for every k of the
range at once: the quantifier over k is inside the set.

## Scope

With `d = 3/log(4/3) = 10.428...` and natural logarithms, the factor is
`e^(-k/d)` and the range is `0 <= k <= d log m`, since
`2 - log_2 3 = log_2(4/3)`. So (1) says that the orbit of m under the
ordinary map follows the curve `m e^(-k/d)` within a factor `m^(±ε)`
until that curve reaches 1. For a real `X >= 1`, at most `C X^(1-D)` of
the integers `m <= X` are outside (1).

C and D depend on ε and the paper does not compute them; the statement is
for each fixed ε and gives no bound at a named size. Theorem 1.9 (page 5)
asserts of the same set only that it has natural density 1, with no rate,
so a use that needs the power saving cites Theorem 3.7. The analogue for
the Syracuse map on odd starts is a separate statement of the paper, with
the factor `(3/4)^k`.

[[inselmann_2024_approximation_collatz_map/_index|The source card]]
records one independent reading of the proof.
