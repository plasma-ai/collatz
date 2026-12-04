---
name: theory/models_computation/L10959_polynomial_reader_bank_separators/evidence
title: "Exact evidence"
desc: "Finite domains, exact arithmetic and replay limits."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Exact evidence

[[theory/models_computation/L10959_polynomial_reader_bank_separators/_index|..]]

[[theory/models_computation/L10959_polynomial_reader_bank_separators/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10959_polynomial_reader_bank_separators/evidence/main.py
```

The assets contain five exact integer duals and complete feature or gate definitions. Replay imports L10953's literal row checker and raw scalar evaluator by repository path, compares the unchanged 511-body pool, reconstructs all five banks, reclassifies its 127 globally polynomial raw bodies, and checks every dual price and positive margin exactly. The raw representation and scalar evaluator are compared on every endpoint charged by the polynomial dual. Unseen endpoint gates give zero columns and are covered by that reduction. No discovery solver is rerun.

Runtime is approximately under a minute. The repository's existing Python
environment supplies the dependencies; no optimizer or network access is
needed. Python integers, object-integer NumPy arrays, FLINT integers and
rationals, and SymPy exact arithmetic are used where applicable. No floating
value supplies a theorem check. `--quick` has the same full finite coverage.
Explicit failures and the shared Checker retain nonzero exits under
`python -O`. Inputs resolve relative to their scripts. Disposable reports
go only to ignored `output/`; cached success is never an input.

These are author checks, not an independent examination. They do not prove
an infinite structural theorem or the Collatz conjecture. Infinite claims
rest on the owning proof and its stated dependencies.
