---
name: theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions/evidence
desc: "Solver-free replay of three full rational covariance identities and their actual affine-state interfaces."
tags: []
sources: []
created: 2026-10-27T22:41:00Z
updated: 2026-12-04T04:00:12Z
---

# theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions/evidence

[[theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8295_orthogonal_affine_obstructions/evidence/main.py|main.py]]: ...

***

Run `main.py` with `uv run --no-sync python` from the repository
root. Its optional `--assets` path allows corruption tests without
editing the retained witnesses. The default assets contain only the
exact matrices, positive supports and rational weights; optimizer
messages and numerical iterates are not premises.

The checker derives the targets from the fixed matrices, checks every
entry of each covariance, verifies length balance and positivity,
and compares the coefficient representation with independent affine
iteration. It also checks the scalar-cycle and two-dimensional word
interfaces. These are author checks, not independent examination.

`assets/README.md` describes the files in `assets/`.
