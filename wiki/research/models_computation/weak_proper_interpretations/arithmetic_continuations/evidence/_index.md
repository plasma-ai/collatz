---
name: research/models_computation/weak_proper_interpretations/arithmetic_continuations/evidence
desc: "Exact finite potential identities, arithmetic moment evaluator, periodic products and nonidempotent native dual witnesses."
tags: []
sources: []
created: 2026-10-28T03:02:10Z
updated: 2026-10-28T03:02:10Z
---

# research/models_computation/weak_proper_interpretations/arithmetic_continuations/evidence

[[research/models_computation/weak_proper_interpretations/arithmetic_continuations/_index|..]]

[[research/models_computation/weak_proper_interpretations/arithmetic_continuations/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/weak_proper_interpretations/arithmetic_continuations/evidence/main.py
```

The full deterministic check uses integers and rational arithmetic with the
shared Checker. It verifies the five retained finite residue-potential
identities, the exact periodic product differences, an actual-prefix carry
moment evaluator against enumeration, its residue-observability counterexample,
and three retained dual witnesses for specified nonidempotent state maps.
It takes a few seconds and writes no products. No solver or numerical
eigenvalue is used. The JSON assets are exact rational candidate witnesses
obtained by finite linear algebra or linear-program discovery; the driver
reconstructs and checks the identities themselves.

These are finite first tests. They do not prove a zero-variance theorem,
a general nonidempotent exclusion, an all-modulus spectral gap, or boundedness.
