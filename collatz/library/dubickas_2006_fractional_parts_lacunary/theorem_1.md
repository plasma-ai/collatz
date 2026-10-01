---
name: library/dubickas_2006_fractional_parts_lacunary/theorem_1
title: "Theorem 1"
desc: |
  A shifted fractional-part bound for lacunary sequences of positive real numbers.
tags: []
sources: []
created: 2026-09-05T00:00:00Z
updated: 2026-09-05T00:00:00Z
---

# Theorem 1

***

Source: [[library/dubickas_2006_fractional_parts_lacunary/_index|Dubickas]],
Mathematica Scandinavica **99** (2006), p. 136.

For every real `nu`, every `r > 0`, and every sequence of positive real
numbers `t_0 < t_1 < ...` satisfying `t_{n+1} ≥ (1+r^{-1})t_n` for all
integers `n ≥ 0`, there exists `xi > 0` such that

\[
\{\xi t_n+\nu\}\le\min\bigl(r,1-2(3r+6)^{-2}\bigr)
\qquad(n\ge0).
\]

Braces denote fractional part. The shift is fixed before choosing the
multiplier, and the same multiplier works for every index.

**Read status: claims checked; proof not verified.** The source divides
its proof between the tail-sum bound of Theorem 4 and a nested-interval
argument in Section 4. These proof components are pointers only.

The statement permits arbitrary real frequencies and an existential positive
real multiplier. It does not prescribe a rational multiplier, an integer
starting value, or a sequence arising from Collatz iterates.
