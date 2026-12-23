---
name: theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/evidence
desc: |
  Exact counts for chains of two or three original ones and rational
  logarithm bounds for both stationary fractions.
tags: []
sources: []
created: 2026-12-23T00:49:11Z
updated: 2026-12-23T01:03:31Z
---

# theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/evidence

[[theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/_index|..]]

[[theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/evidence/main.py
~~~

Both modes, including `--quick`, check all rows in about a second.
Only the repository checker and Python standard library are needed.

The program enumerates all legal patterns for chains of length
two and three, then all ordered pairs. It groups equal choices
under a common symbol and takes the minimum total stay count
over the pairs giving each record. It checks the two pattern
polynomials, the two record counts and the record weight sums
in both rows of the
[[theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/_proof|entropy calculation]].

The calculations use integers and exact fractions. The sixteen
terms and tail bound in Section 6 enclose logarithms. The checks
cover the spread comparisons, window margins, sampling
inequalities, tangent slopes, coefficients and finite errors.

There is no known nontrivial positive cycle to test. The checks
do not cover the imported results or their computations, the
pair identification or the entropy argument.
