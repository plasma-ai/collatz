---
name: research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence
title: "Exact balanced-comparison and transport evidence"
desc: "Deterministic rational certificate replay, parameterized basis instances, native integer sources and successive original-bank exchanges."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T18:49:55Z
---

# Exact balanced-comparison and transport evidence

[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/_index|..]]

[[research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence/main.py|main.py]]: ...

***

Run from the repository environment:

```sh
uv run --no-sync python -O wiki/research/models_computation/annular_gluing/coupled_payment/original_bank/balanced_comparisons/evidence/main.py
```

The default and --quick runs check the same bounded suite, using integer
and rational arithmetic and python-flint. Expected runtime is under five
minutes on one core, with memory below 4 GiB. No discovery search or
floating optimization is rerun or trusted. Every obligation remains
active under Python optimization; failure exits nonzero.

The assets contain actual words, exact rational duals, polynomial rows,
antichain row witnesses, defect periods and positions, and integer
originals. The checker reconstructs convolution equations, determinants,
native paths, cleared dividends and costs. It also rebuilds the cluster
and two-defect bases, the singular feedback matrix, and the original
transport calculation. Cached ranks, prices and success flags are never
substitutes for those checks.

The finite checks supplement the written parameterized proofs. They
refute the two stated universal finite suppliers, but prove no cofinal
cost theorem, native exclusion, arbitrary bank renewal or Collatz
termination. No independent verification tier is asserted.
