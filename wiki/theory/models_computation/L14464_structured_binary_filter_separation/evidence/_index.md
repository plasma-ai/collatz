---
name: theory/models_computation/L14464_structured_binary_filter_separation/evidence
desc: |
  Enumerate integer Taylor coefficients through index
  nineteen by outward interval bounds. Check the small
  cyclotomic values and determinant constants.
tags: []
sources: []
created: 2026-12-23T04:49:37Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/L14464_structured_binary_filter_separation/evidence

[[theory/models_computation/L14464_structured_binary_filter_separation/_index|..]]

[[theory/models_computation/L14464_structured_binary_filter_separation/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/models_computation/L14464_structured_binary_filter_separation/evidence/main.py
~~~

Both modes use the same checks and take about a second.
The optional `--quick` flag leaves the ranges unchanged.
The only requirements are the standard library and the
repository checker.

Intervals have integer endpoints in units of $2^{-110}$.
Multiplication uses all four endpoint products. Reciprocals
are taken only on positive intervals. Each operation rounds
both endpoints outwards. At each index the coefficient
recursion in the [proof](../_proof.md) is solved for the
next integer, keeping every integer in the interval. If a
Schur denominator can vanish, a branch passing the available
bounds is retained. The program checks the layer counts and
also verifies survival through eight steps for an interval
containing the real root of $X^3-X^2-X-1$.

The other comparisons use integers and rational numbers.
The program obtains the cyclotomic evaluations by division
over proper divisors through index $200$ and tests all
nineteen small totients with index above one. It checks
the powers used in the table and in the logarithm bounds.
The reduction to these finite tests and the determinant
argument are on paper.
