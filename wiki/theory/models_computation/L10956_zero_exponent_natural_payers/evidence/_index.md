---
name: theory/models_computation/L10956_zero_exponent_natural_payers/evidence
title: "Exact evidence"
desc: "Finite domains, exact arithmetic and replay limits."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Exact evidence

[[theory/models_computation/L10956_zero_exponent_natural_payers/_index|..]]

[[theory/models_computation/L10956_zero_exponent_natural_payers/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/theory/models_computation/L10956_zero_exponent_natural_payers/evidence/main.py
```

The support test checks three finite word collisions, all residues modulo 3^h for bases 2,4,16 and h=1,...,9, the exact integer Fourier-contraction bound on these cases, and nine complete inverse paths of depths 2,...,10 (up to 531 bits). The controls replay every shortcut edge of the native 3x-1 cycles through 5 and 17 and the 5x+1 cycles through 13 and 17, including their even vertices. Their positive odd margins are 2,7,3,3. These finite tests do not replace the compact-semigroup or modular-coverage proofs.

Runtime is approximately a few seconds. The repository's existing Python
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
