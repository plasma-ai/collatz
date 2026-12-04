---
name: theory/models_computation/L10958_linear_natural_payer_obstruction/evidence
title: "Exact evidence"
desc: "Finite domains, exact arithmetic and replay limits."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Exact evidence

[[theory/models_computation/L10958_linear_natural_payer_obstruction/_index|..]]

[[theory/models_computation/L10958_linear_natural_payer_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10958_linear_natural_payer_obstruction/evidence/main.py
```

Rational periods with denominator 3^e for e=1,...,9 are checked against exact windows of widths 1,...,5 and four finite-state models: parity, two parity bits, residue 5, and a nondeterministic unambiguous component. The linear bimachine test compares its matrix, marked-position, and unique additive-path evaluations on all 1023 words of lengths 0,...,9, including coefficient-two crossings. The gated-length test enumerates its retained collision choices and verifies actual two-edge counterexamples, including 3095 -> 4643 -> 6965 with readouts 13,1,14. The entropy limit and universal obstruction are proved in prose, not by these samples.

Runtime is approximately several seconds. The repository's existing Python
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
