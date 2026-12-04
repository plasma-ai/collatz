---
name: theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction/evidence
desc: "Exact projection traces, three actual numeral families, and all three odd-tail coefficient regimes."
tags: []
sources: []
created: 2026-10-27T22:30:00Z
updated: 2026-10-27T22:35:35Z
---

# theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8294_three_dimensional_unipotent_projection_obstruction/evidence/main.py|main.py]]: ...

***

Run `main.py` with `uv run --no-sync python` from the repository root.
The checker uses standard-library rational arithmetic. It compares
the universal trace formula with direct matrix evaluation, checks
the three exact numeral families, and compares formula (5) with
independent digit iteration. Exact finite differences recover the
quartic, cubic, and quadratic coefficients of the native tail
comparisons, including the odd translation and the actual initial
run.

The proof establishes the parameter-uniform and infinite-family
implications. These finite checks target the interfaces most prone
to sign, carry, or prefix errors; they are author evidence, not
independent verification.
