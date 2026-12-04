---
name: theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/evidence
desc: "Exact checks of the scalar tail interface, actual numeral counts, and prefix-preserving affine translation transfer."
tags: []
sources: []
created: 2026-10-27T22:25:00Z
updated: 2026-10-27T22:35:35Z
---

# theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8293_three_dimensional_shear_projection_obstruction/evidence/main.py|main.py]]: ...

***

Run `main.py` with `uv run --no-sync python` from the repository root.
The standard-library checker uses exact rational arithmetic and no
solver. It compares bottom-coordinate formulas with independent
affine iteration, checks both actual count families and the power-of-two
comparison, and compares the states of the matched-prefix transfer.
It also follows the six native steps and checks the bounded controls.

The proof supplies the universal parameter and infinite-family
arguments. The finite executable checks validate interfaces and
potential counterexamples; they are not a substitute for those
arguments or an independent examination.
