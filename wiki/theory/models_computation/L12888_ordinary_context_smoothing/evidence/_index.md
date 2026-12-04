---
name: theory/models_computation/L12888_ordinary_context_smoothing/evidence
title: "L12888 evidence"
desc: "Exact rerunnable author checks for L12888, with the finite scope separated from its mathematical reduction."
tags: []
sources: []
created: 2026-10-29T22:43:44Z
updated: 2026-10-29T22:43:44Z
---

# L12888 evidence

[[theory/models_computation/L12888_ordinary_context_smoothing/_index|..]]

[[theory/models_computation/L12888_ordinary_context_smoothing/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L12888_ordinary_context_smoothing/evidence/main.py
```

The driver uses the repository Checker and exact integer/Fraction arithmetic. All checks survive Python optimization. Required inputs are reconstructed from the displayed definitions and the explicit fixtures in the driver; no private file or cached success is read. The proof supplies all infinite quantifiers and ordinary recovery. These author checks do not award independent verification or establish unrestricted source coverage.

The scalar domain has m=2,...,10, n=3,...,50 and every high-letter
count with 3^n<2^E<4^n; a fixed seed selects the ordering. It contains
973 profiles and 3565 shifts. Prime-selector divisibility is checked for
m<=80. Context checks cover 602 isolated-five rational profiles and
584 concatenations of one to three cores, with low gaps in {4,5,7,10}
and high lengths in {1,2}; 406 have D>0 and E<2n. Rational height is
checked only under its stated lower-label hypothesis, while symbolic
core coefficients prove the all-H>=1 inequalities. The driver also
reconstructs the mathematically bounded 44- and 4844-tail domains,
the nine isolated-five failures, the triple-five failure, and both
coefficient-five controls. A full run usually takes a few seconds.
