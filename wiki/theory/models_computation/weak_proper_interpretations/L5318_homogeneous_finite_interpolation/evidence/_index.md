---
name: theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation/evidence
desc: "Exact cardinal interpolation and a literal counterexample to the resulting degree-46 value."
tags: []
sources: []
created: 2026-10-26T19:20:00Z
updated: 2026-10-26T19:30:38Z
---

# theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation/evidence

[[theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5318_homogeneous_finite_interpolation/evidence/main.py
```

The full deterministic check uses exact integer and rational arithmetic;
L5317 also uses an exact quadratic field. Expected runtime is a few
seconds. The programs use the repository `Checker` and remain effective
under `python -O`. They check the displayed construction and finite
comparisons. The general mathematical implications are proved on the
claim pages; these are author checks and confer no independent tier.
