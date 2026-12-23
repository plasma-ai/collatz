---
name: theory/g0_cycles/L14472_first_descent_cone_and_normalized_cofactors/evidence
desc: |
  Check first run intervals, signed exponents modulo 2^128
  and the constants for the tail and conditional comparisons.
tags: []
sources: []
created: 2026-12-23T04:47:44Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/L14472_first_descent_cone_and_normalized_cofactors/evidence

[[theory/g0_cycles/L14472_first_descent_cone_and_normalized_cofactors/_index|..]]

[[theory/g0_cycles/L14472_first_descent_cone_and_normalized_cofactors/evidence/main.py|main.py]]: ...

***

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g0_cycles/L14472_first_descent_cone_and_normalized_cofactors/evidence/main.py
~~~

The full check takes about ten seconds using integers and
fractions from the standard library and the repository checker.
It counts all $5116969988$ positions before skipping intervals
as in the [proof](../_proof.md), tests the three candidates
and checks the cost at the sole strict row. It builds two
signed exponent lists, counts the matching pairs and finds the
least positive difference by circular predecessor searches.
A separate substitution tests that witness.

With `--quick` the run takes about a second, restricting the
first runs to $256$ and the cofactors to values below $4096$.
Both modes check the logarithm witness, the tail comparisons,
the normalization factor and the four conditional budgets.
Neither mode checks the published theorem, the proof of
coverage or any radical hypothesis.
