---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evidence
desc: Exact finite witnesses for affine image membership, primitive content, tail-bit counterexamples, weighted certificates, preimage bounds and polynomial modules.
tags: []
sources: []
created: 2026-10-26T12:16:26Z
updated: 2026-10-26T12:16:26Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evidence

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evidence/main.py
```

Expected runtime is seconds to a few minutes. It writes no files and
requires only the repository's existing evidence dependencies. Verdicts
use exact integer or rational arithmetic and the shared Checker, including
under `python -O`. No floating logarithm decides a check.

The assets are mathematical witnesses selected by exact HNF, Gauss or
weighted LLL computations. They are inputs, not saved success output:

- `window_directions.json` gives two primitive original-seed pairs and
  their full raw contents in one specified image. The checker rebuilds
  that image and verifies membership and the exact higher precision.
- `weighted_polynomials.json` gives one polynomial for each of five word
  families at four degrees. The checker rebuilds the full kernels,
  verifies the nonzero minimum bits, and checks the displayed norm bounds.
- `preimage_lattices.json` gives all 42 tested directions and integer
  bases. Full lattice equality and exact Gram--Schmidt lower bounds
  are recomputed, including preimages of every multiple and the zero image.
- `module_rows.json` gives both primitive polynomial rows on the stated
  fifteen-point grid. Approximation, determinant, degree, gcd, precision
  and root conditions are checked directly, without trusting how the rows
  were discovered.
- `full_kernels.json` retains the complete bases needed by the valuation,
  saturation, volume and multiplier comparisons. Equation membership,
  a primitive-lattice certificate from the transposed basis HNF, and a
  matching modular rank lower bound check equality with the full integer
  kernel. This avoids rebuilding a large ambient transformation matrix.

The two small parity counterexamples and the actual cycle controls are
constructed directly by the entry point. The universal algebraic
statements are proved in prose; finite checks do not certify the cofinal
height supplier or positive integer realization of any infinite word.
Selected-basis comparisons may depend on the reduction algorithm. Their
meaning is the stated finite construction, never an unrestricted optimum.
