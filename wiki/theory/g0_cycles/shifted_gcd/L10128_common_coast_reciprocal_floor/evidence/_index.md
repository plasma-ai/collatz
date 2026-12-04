---
name: theory/g0_cycles/shifted_gcd/L10128_common_coast_reciprocal_floor/evidence
title: "Exact executable evidence"
desc: "The checker constructs rigorous 7000-bit logarithm intervals, recomputes the common continued-fraction prefix and checks the exact denominator inequalities. Expected runtime: a few seconds."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T18:36:03Z
---

# Exact executable evidence

[[theory/g0_cycles/shifted_gcd/L10128_common_coast_reciprocal_floor/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10128_common_coast_reciprocal_floor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10128_common_coast_reciprocal_floor/evidence/main.py
```

The checker constructs rigorous 7000-bit logarithm intervals, recomputes the common continued-fraction prefix and checks the exact denominator inequalities. Expected runtime: a few seconds.

Default and `--quick` run the same finite checks. Arithmetic is exact,
using integers, rational numbers, and the installed SymPy where stated.
Checks use `tools.Checker` and remain active under `python -O`.
The exact convergent integers in `assets/continued_fraction.json` are recomputed. No cached success output is consumed. Required inputs resolve from this
tree; disposable products are not written. Universal conclusions rely
on the written argument, not on the number of tested examples.
