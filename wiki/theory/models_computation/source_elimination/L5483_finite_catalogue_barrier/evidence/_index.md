---
name: theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/evidence
desc: "Exact finite basin, phase and multiplier checks used in the all-clock product-adic obstruction."
tags: []
sources: []
created: 2026-10-26T21:00:00Z
updated: 2026-10-26T21:10:14Z
---

# theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/evidence

[[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/_index|..]]

[[theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/evidence/main.py|main.py]]: ...

***

[main.py](main.py) recomputes the complete positive orbits of 1 through 7,
the small negative-map basin exclusions, all three cycle phases, and the
two candidate post-cut multipliers. The potential's nonexceptional
inequality is checked by its rational cubed bound. No finite search is
used to infer an infinite inverse-clock exclusion.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/source_elimination/L5483_finite_catalogue_barrier/evidence/main.py

The run uses exact arithmetic, takes less than a second and fails nonzero
under Python optimization as well. The universal proof is on the proof
page; this evidence supplies no independent verification.
