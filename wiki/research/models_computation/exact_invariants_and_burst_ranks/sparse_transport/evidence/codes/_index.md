---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes
title: "Exact evidence for changing return codes"
desc: "Integer and rational checks of return seeds, structured-code forms, unchanged-source windows, failed Padé margins and positive integer approximation certificates."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:53:05Z
---

# Exact evidence for changing return codes

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/main.py|main.py]]: ...

***

The entry point `main.py` checks the finite identities and witnesses used by
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/return_code_arithmetic|the arithmetic of changing return codes]]
and claims L5172--L5178. Universal conclusions rest on their mathematical
proofs; the finite panels do not prove convergence or a global energy bound.
All calculations use Python integers and `Fraction`, with optimization-immune
obligations reported through the shared `Checker`.

From the repository root, run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/codes/main.py
```

Default and `--quick` run the same suite, normally under a minute. No
external data, cached success result or private path is read. The only
stored input is `assets/pade_witnesses.json`, the explicit 96-center
irregular word and the exact target values for its negative-margin witness
and the perturbed affine direct witness. The other center lists and finite
domains are defined explicitly in the helper modules.

- `util/structured.py` checks guards, the source-dependent ternary pin,
  valuations at changed centers, native control cycles, the Thue-Morse
  product and pair balance, unequal-degree q-binomial forms, denominator
  degrees, finite-source bounds and the complete two hard-source paths.
- `util/adaptive.py` solves exact direct Padé systems. Its one expected
  singular system is explicit; all other displayed valuations require a
  unique least term below the uncomputed-tail bound.
- `util/paired.py` checks the paired stream and common even denominator,
  primitive integer heights and certified negative margins. It does not
  infer a theorem from initially positive margins.
- `util/windows.py` checks the formal operator across parameters and later
  affine windows after arbitrary earlier macros, with original ranks kept
  unchanged. Sparse-defect inputs extend through 43 and 295 macros.
  Literal paired words are checked on the smaller paths; the longer path
  checks every exact binary guard and coupled ternary valuation.
- `util/positive.py` is a first test of positive integer approximants at precisions
  128 through 2048 bits. It checks signs, exact congruences, complete finite
  original-source paths and the negative rational control. It supplies no
  asymptotic bound on the positive forms' heights.

All exact inputs needed for these checks are in this directory. Output is
disposable and is not used to verify a claim. No independent-review or
formal-verification standing follows from a passing run.
