---
name: theory/models_computation/L10957_payer_polynomial_degree_transfer/evidence
title: "Exact evidence"
desc: "Finite domains, exact arithmetic and replay limits."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Exact evidence

[[theory/models_computation/L10957_payer_polynomial_degree_transfer/_index|..]]

[[theory/models_computation/L10957_payer_polynomial_degree_transfer/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10957_payer_polynomial_degree_transfer/evidence/main.py
```

Five literal inverse paths of depths 2,...,6 refute the rare all-one scope countermodel. A parity-gated linear family retains its degree on equal matrices. A twelve-state example checks full matrix equality for 00111100 and 11000011, its three C2 x C2 diagonal components, coefficient-two intercomponent entry, N^3=0 and N^2!=0, unit collars, and output 4*t^2 for t=1,...,9. These examples do not verify the published ambiguity criterion or the universal degree-transfer proof.

Runtime is approximately one second. The repository's existing Python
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
