---
name: theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/evidence
desc: |
  Bound the 211 terms of the entropy recursion by exact rational
  arithmetic. Check the loss after sixteen iterations and the
  comparison at band ratio 3.01.
tags: []
sources: []
created: 2026-12-23T00:46:23Z
updated: 2026-12-23T01:03:31Z
---

# theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/evidence

[[theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/_index|..]]

[[theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/evidence/main.py|main.py]]: ...

***

The program checks the scalar inequalities in
[Section 5 of the proof](../_proof.md). It brackets $\ln 2$,
computes each tail weight from the 211 weights, and checks the
range needed for the exponential series and derivative bounds.
All series bounds, outward roundings, the final contraction
estimate and the comparison at $R=3.01$ use integers and exact
fractions. The program uses the standard library and the
repository checker.

Run from the repository root.

~~~sh
uv run --no-sync python wiki/theory/g2_divergence/div/L14351_confinement_with_a_fitted_correction_law/evidence/main.py
~~~

The run takes less than a second after startup. The optional
`--quick` flag runs the same calculation. Neither mode tests the
asymptotic residence bound, the Subspace Theorem, the projection
or entropy arguments, or the construction of approximate laps.
