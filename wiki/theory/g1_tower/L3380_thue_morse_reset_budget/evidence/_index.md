---
name: theory/g1_tower/L3380_thue_morse_reset_budget/evidence
desc: |
  Exact auxiliary-series, valuation, common-denominator, paired-reset,
  finite-realizer and cyclic-control checks for the uniform block budget.
tags: []
sources: []
created: 2026-10-26T10:30:00Z
updated: 2026-10-26T10:38:23Z
---

# theory/g1_tower/L3380_thue_morse_reset_budget/evidence

[[theory/g1_tower/L3380_thue_morse_reset_budget/_index|..]]

[[theory/g1_tower/L3380_thue_morse_reset_budget/evidence/main.py|main.py]]: ...

***

From the repository root run:

~~~sh
uv run --no-sync python wiki/theory/g1_tower/L3380_thue_morse_reset_budget/evidence/main.py
~~~

The entry point uses standard-library integer and rational arithmetic and
the repository Checker. It has no quick mode and takes a few seconds.
Failures produce a nonzero exit, including under Python optimization.

It checks the auxiliary polynomial through degree 31, including its
exact first nonzero coefficient; its 2-adic leading valuation at d=2,...,8
and h=0,...,3; and the common-denominator numerator bound at d=2,...,5
and h=0,...,2 on deliberately close rational approximants.
For d=2,...,6 and n=1,...,5 it checks both complementary reset words
on positive and negative rational inputs, varying finite positive-integer
realizers, and rational backward extensions of odd integral endpoints.
The exact height inequality, precision lower bound, three cyclic controls,
and the seed-seven zero are retained.

The all-order approximation theorem and integer exclusion are proved in
prose. A finite passing sample does not prove their asymptotic conclusions.
