---
name: theory/g1_tower/L12557_selected_quadratic_certificates/evidence
title: Exact selected-quadratic replay
desc: |
  A reduction-free, optimization-free replay of full integral selected classes and boundary/sign/determinant certificates.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T15:00:44Z
---

# Exact selected-quadratic replay

[[theory/g1_tower/L12557_selected_quadratic_certificates/_index|..]]

[[theory/g1_tower/L12557_selected_quadratic_certificates/evidence/main.py|main.py]]: ...

***

The owner is [[theory/g1_tower/L12557_selected_quadratic_certificates/_index|L12557's precise finite statement]].
Its [proof](../_proof.md) specifies the source domains and mathematical
reduction. Run the full check from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L12557_selected_quadratic_certificates/evidence/main.py
```

Python, the repository's `tools.Checker` and `python-flint` are the
dependencies. Every theorem check uses exact integer or rational
arithmetic and is active under `python -O`; logarithms are display
diagnostics. The default checks the whole domain and no quick mode
is provided. Expected runtime is under two minutes, one thread and
under 4 GiB. No outputs are written.

The inputs under `assets/` are complete mathematical witnesses:

- `sources.json` retains the fixed positive starts and full block words
  used for the unit and primitive prefix controls. They originate in
  explicit finite parity-word realizations, and are independently
  validated here by every literal step and the source identity.
- `ternary_*.json` and `binary_*.json` contain the full integral primal
  coefficient arrays and rational dual coordinates from weighted lattice
  searches. Their membership and full price are replayed against newly
  reconstructed saturated kernels; the search bases are unnecessary.
- `boundary_*.json` retains the affine contact coordinates, full tail
  period basis, reduced integral left inverse and both unreduced and
  reduced selected forms. The unreduced left inverse is unnecessary:
  its retained form is checked directly, while the reduced inverse
  certifies both period inclusions and the projector.
- `cones_*.json` retains every polynomial lift, its source weights and
  complete coefficient content. `approximants_*.json` retains the full
  integer three-row polynomials and determinant. These are checked by
  multiplying out their mathematical identities, without replaying the
  search or trusting search history.
- `shells.json` retains the exact coefficientwise precisions and full
  high-row contents; both are recomputed from the original coefficients.

Every asset is below one megabyte. There are no hash pins, private paths,
cached success dependencies or omitted scalar denominators. Rerunning
the checker certifies these finite obligations only, not an asymptotic
statement or an independent verification tier.
