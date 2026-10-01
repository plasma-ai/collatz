---
name: library/bohm_sontacchi_1978_cycles_given_length/proposition_5
title: "Proposition 5: the integer cycle criterion"
desc: |
  Printed criterion: an integer returns to itself after n shortcut steps
  (a cycle of length dividing n) iff it is the rational
  (sum 3^{m-k-1} 2^{v_k}) / (2^n - 3^m) for exponents with v_{i-1} < v_i for
  1 <= i < m and v_m = n; the bare reading also needs v_{m-1} < n (x = 4
  otherwise), as Proposition 4's exponents always satisfy.
tags: []
sources: []
created: 2026-09-09T14:08:18Z
updated: 2026-09-09T14:08:18Z
---

# Proposition 5: the integer cycle criterion

[[library/bohm_sontacchi_1978_cycles_given_length/_index|Source digest]]

***

## Statement

Let u be the map on the integers with u(x) = x/2 for even x and
u(x) = (3x + 1)/2 for odd x. For every integer x: there is n in P with
u^n(x) = x if and only if there are v_0, v_1, ..., v_m in N with
v_{i-1} < v_i for 1 <= i < m and v_m = n such that

    x = ( sum_{k=0}^{m-1} 3^{m-k-1} 2^{v_k} ) / ( 2^n - 3^m ).

This is display (*) on page 263, with the printed quantifiers: n is any
return time of x, not necessarily its least period, and the strict
inequalities are printed for 1 <= i < m only. P and N are the paper's
symbols for the positive integers and the naturals; the inspected pages
do not state whether 0 belongs to N. Under Proposition 4's parametrization
v_0 = n_0 is 0 when the first step is odd, so that reading needs 0 in N;
this is an interpretation, not a printed clause. The sequence comes from
Proposition 4: for a pattern with n_j even steps before the j-th odd step
(and n_m after the last), v_i = i + n_0 + ... + n_i, so m is the number of
odd steps among the n steps, v_k is the step count at which the k-th odd
step occurs, and v_m - v_{m-1} = 1 + n_m >= 1. A reader who uses (*) as a
bare criterion on natural numbers must impose v_{m-1} < v_m = n as well:
with m = 1, n = 2 and (v_0, v_1) = (2, 2) the display gives x = 4, whose
orbit 4, 2, 1, 2, ... never returns to 4. The printed proof reads the
alternation of the two branches off the exponents, so the last odd step
precedes the end of the period, and the printed proof of Proposition 6
bounds each 2^{v_k} by 2^{n-m+k}, which needs v_{m-1} < n (the display
on page 264 prints the exponent as n - m - k, a misprint: the equality
2^{n-m} (3^m - 2^m) that follows holds only with n - m + k).

## Proof and use

**Read status: claims checked; proof read, not independently verified.**
The printed proof (pages 263–264) observes that x/2 is an integer only for
even x and (3x + 1)/2 only for odd x, so an alternation of the two branches
that returns an integer to itself is the alternation that u performs; the
formula is then Proposition 4 with u^n(x) = x. The converse reads the same
alternation off the formula.

The criterion reduces the search for integers returning after n steps
(cycles whose least period divides n) to the at most 2^n rationals of the
displayed form and, with Proposition 6, bounds them by |x| < 3^n. It does
not exclude any cycle by itself. The
corpus proves its own version of the arrangement:
[[theory/g0_cycles/L184_cycle_subsum_nondegeneracy/_index|L184]] reads
[[theory/g0_cycles/L2_cycle_equation_admissibility/_index|L2's cycle
equation]] in odd-map coordinates and names the rearranged display the
Böhm–Sontacchi form; the exponent bookkeeping there (positions of the odd
steps, sign of 2^n - 3^k) must be matched against v_0 < ... < v_m = n
before this page is cited for a specific display.
