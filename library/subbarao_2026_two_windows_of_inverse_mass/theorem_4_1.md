---
name: subbarao_2026_two_windows_of_inverse_mass/theorem_4_1
title: "Theorem 4.1, errors in the component totals"
desc: |
  The errors after summation by component have first norm
  smaller than every inverse power of the starting date.
tags: []
sources: []
created: 2026-12-24T16:29:47Z
updated: 2026-12-24T17:27:56Z
---

# Theorem 4.1, errors in the component totals

[[subbarao_2026_two_windows_of_inverse_mass/_index|Source digest]]

***

**Read status: claims checked.**

## Statement

Report II, pp. 6–7, Theorem 4.1. For the vector $U_n$ of
[[subbarao_2026_two_windows_of_inverse_mass/theorem_3_1|Theorem 3.1]], put $I=\lfloor n/5\rfloor$
and $X=\lfloor(4/3)^n\rfloor-1$. Use the signed sources $\psi_i$
of (2.1)–(2.3) on p. 3. For $n\ge12$ and every $A>0$,
$$
 \sum_C\left|\sum_{y\in C} U_n(y)-\kappa d_C\right|
 \le\frac{2^{I+1}-1}{3\lfloor X/2\rfloor}
        +\sum_{i>I}\|\psi_i\|_1=:\epsilon_n\ll_A n^{-A}.
$$
The site sum runs over positive odd integers.

## Argument

An early source through $X$ keeps all its weight in its own
component, whether or not it has joined the chosen path. The
periodic recursion cancels outside the cutoff, leaving a summable
tail for the larger sites. The [[../wiki/theory/models_computation/tao_power_rate/L15020_separating_mass_on_cycles_and_rays/_proof|estimate for shorter windows]]
uses the same proof. The rate need not hold before summation
by component.
