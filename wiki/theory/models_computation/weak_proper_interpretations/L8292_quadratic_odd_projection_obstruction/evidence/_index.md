---
name: theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction/evidence
desc: "Full exact replay of the 28-edge covariance, universal affine features, and the matched-prefix transfer."
tags: []
sources: []
created: 2026-10-27T22:05:00Z
updated: 2026-12-04T04:00:12Z
---

# theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8292_quadratic_odd_projection_obstruction/evidence/main.py|main.py]]: ...

***

Run `main.py` with `uv run --no-sync python` from the repository root.
The full standard-library checker needs no optimizer. The optional
`--certificate` argument permits an alternate JSON input for corruption
tests; by default it reads the retained witness.

The witness was discovered by linear programming on native edges through
8192 and reconstructed over the rationals. Replay checks all 64 matrix
entries, positivity, native-domain validity and exact length balance.
It also compares the feature formulas to independent affine iteration,
checks both scalar count families, and follows the actual six-step
transfer before comparing its remaining features. These are author
checks and do not constitute independent verification.

`assets/README.md` describes the files in `assets/`.
