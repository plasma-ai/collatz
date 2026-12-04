---
name: theory/models_computation/L12889_finite_context_kernel_recovery/evidence
title: "L12889 evidence"
desc: "Exact rerunnable author checks for L12889, with the finite scope separated from its mathematical reduction."
tags: []
sources: []
created: 2026-10-29T22:43:44Z
updated: 2026-10-29T22:43:44Z
---

# L12889 evidence

[[theory/models_computation/L12889_finite_context_kernel_recovery/_index|..]]

[[theory/models_computation/L12889_finite_context_kernel_recovery/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L12889_finite_context_kernel_recovery/evidence/main.py
```

The driver uses the repository Checker and exact integer/Fraction arithmetic. All checks survive Python optimization. Required inputs are reconstructed from the displayed definitions and the explicit fixtures in the driver; no private file or cached success is read. The proof supplies all infinite quantifiers and ordinary recovery. These author checks do not award independent verification or establish unrestricted source coverage.

Context elimination is checked on 224 rational-potential fixtures,
all processed-letter positions for state lengths one through seven.
The check evaluates each coefficient's reduced denominator separately,
so cancellation is tested beyond integer-potential coincidences.
There are 1595 exact dyadic and triadic locality checks on the five
displayed words, and 842 admissible one-cut binary controls through
length eight. Formal fixed-cycle arithmetic in the locality check does
not assume positive or integral labels. The ordinary coefficient-five
416-to-216 control and the repeated-terminal span qualification are
checked separately. A full run usually takes a few seconds.
