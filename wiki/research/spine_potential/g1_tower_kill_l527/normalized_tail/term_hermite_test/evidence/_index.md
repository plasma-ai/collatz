---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/term_hermite_test/evidence
desc: |
  Exact reconstruction of the binary tape, term lattice and normalized
  forward and reversed Hermite rows at orders three through seven.
tags: []
sources: []
created: 2026-10-26T13:30:00Z
updated: 2026-10-26T13:30:00Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/term_hermite_test/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/term_hermite_test/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/term_hermite_test/evidence/main.py|main.py]]: Recompute all exact inputs and test the finite height failures.

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/term_hermite_test/evidence/main.py
```

The full finite domain is n=3,...,7, with both coefficient orders.
All tape bits, depths, affine factors and permutation generators are
reconstructed. Chunked Hermite reductions retain exact unimodular
transformation checks, so no sampled generator subset is substituted.
The primitive rows, removed monomial factors, norms, residue tests,
and modular evaluations at a single compatible bank are recomputed.
The value and first-jet budgets are checked against exhaustive finite
permutation costs. No cached output is read.

There is no reduced mode. Optional `--output <path>` writes all finite
inputs and diagnostic row data as a disposable JSON table. Dependencies
are the repository environment, python-flint and the standard library;
the run normally takes less than a minute. The repository Checker is
active under `python -O`. Nothing here proves an infinite binary
extension theorem, a cofinal height statement, or an integer realizer.
