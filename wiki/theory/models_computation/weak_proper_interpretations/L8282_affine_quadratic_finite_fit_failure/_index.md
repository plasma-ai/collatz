---
name: theory/models_computation/weak_proper_interpretations/L8282_affine_quadratic_finite_fit_failure
desc: "A proper rational affine value passes 43 selected comparisons but fails 20 to 10 and an all-ones comparison."
tags: []
sources: []
id: L8282
statement: |
  The rational three-dimensional affine model in
  evidence/assets/affine_fixture.json, with actual leading initialization
  and W(n)=floor(log_2 n)+||z(n)||^2, is uniformly proper and satisfies
  all 43 listed literal shortcut comparisons (41 one-step edges and
  the segments 27->445 in 23 steps and 41->167 in 25 steps). It fails 20->10.
  Its odd matrix has ||A_1^29||_infinity<1 and its first all-ones
  comparison failure among n=2^(k+1)-1, k>=1, occurs at k=69.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/weak_proper_interpretations/L8282_affine_quadratic_finite_fit_failure

[[theory/models_computation/weak_proper_interpretations/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8282_affine_quadratic_finite_fit_failure/evidence/_index|evidence/]]: Solver-free exact replay with finite coverage and explicit mathematical limits.

***

The [exact evidence](evidence/_index.md) certifies the finite assertions.
Properness follows from W>=floor(log_2 n). The matrix-power norm is an
exact rational strict inequality. The failed k=69 edge is

    1180591620717411303423 -> 1770887431076116955135.

The checker tests every earlier positive k. The model was found by affine
fitting and rounding to denominator 1000; its retained entries are exact
inputs, with no numerical tolerance. Author-recorded, tier 0; no independent
review. Selected finite comparisons and structural properness do not give
universal weakness. [[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|The bounded-odd argument]] supplies the
general structural obstruction for a contracting odd map.

## Roadmap

The stated finite-fit failure witness is closed at author standing (tier 0; no independent review or Lean formalization). Extending structural obstructions beyond the classes covered by [[theory/models_computation/weak_proper_interpretations/L8283_translation_drift_obstruction/_index|L8283]] (proved, tier 0) remains unresolved.
