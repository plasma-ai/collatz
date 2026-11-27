---
name: research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/evidence
title: Exact source evidence for local windows and complete cells
desc: Portable reconstruction of Gaussian and compressed sources, signed contents, prefix prices, nonuniform failures and literal weighted reductions.
tags: []
sources: []
created: 2026-10-27T09:17:05Z
updated: 2026-10-27T09:17:05Z
---

# Exact source evidence for local windows and complete cells

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/evidence/main.py
```

The same command with `python -O` retains every failure guard. The full
check takes several minutes and uses the repository's Python environment,
including single-threaded `python-flint`. Inputs are fixed formulas and
parameter grids in `util/`; no required witness depends on private storage.
Every generated polynomial is rebuilt under ignored `output/` before use.
Saved success output is never an input.

The driver checks the following mathematical obligations:

- 120 arbitrary local windows, both multipliers, direct prefix evaluation,
  independent small direct-product checks, actual integer controls for both
  offsets, the missing-endpoint counterexample, and the lattice-body constants.
- The positive-entropy construction's first two exact stages and finite pd
  census; the uniform proof is on its mathematical page.
- Exact single-defect transport, positive products, adaptive absorption and
  signed sums, including the full $9015$ and $3005$ contents and the
  factored determinant of the retained signed witness.
- The six explicit complete-cell sources, both phase equations, original-word
  orders, literal norms, common linear-factor division and all evaluated content.
- Mixed and deep finite prefixes, nine arbitrary continuations with both
  multipliers, finite pd thresholds for four words, multiplier-five height
  loss and the retained admissible root of $\Delta$.
- Fourteen nonuniform two-phase sources, sixteen coupled linear/quadratic
  sources, nine released spaces with sixteen candidates each, six all-circuit
  spaces with $126$ candidates total, and four literal weighted integer
  reductions. Source equations, all factor divisions, order, norm and integer
  roots are checked on the reconstructed coefficients.

Integer and rational comparisons decide all thresholds and best-source
choices. Logarithms are disposable display summaries. The checker pins
the table intervals by exact powers of two. Its main summary groups
obligations; helper checks have independent exceptions that also cause
nonzero exit, including under optimization.

The infinite conclusions use the proofs of
[[theory/g1_tower/L3505_local_gaussian_window/_index|L3505]] and
[[theory/g1_tower/L3506_linear_shallow_burst_exclusion/_index|L3506]], not extrapolation from this finite grid.
The geometric inference refuted by
[[theory/g1_tower/L3504_volume_confinement_rank/_index|L3504]] is distinct from a claim about every Collatz source body.
The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/compressed_sources/limits|failed repairs]] are finite source comparisons and provide no
optimization, saturation, universal H1 supplier or independent review tier.
