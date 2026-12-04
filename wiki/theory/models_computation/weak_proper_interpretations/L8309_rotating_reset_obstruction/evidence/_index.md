---
name: theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/evidence
desc: "Exact characteristic polynomials, initialized affine determinants, suffix visibility and literal finite carry checks for the rotating reset."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:30:11Z
---

# theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L8309_rotating_reset_obstruction/evidence/main.py
```

The driver uses exact SymPy polynomial and rational arithmetic. It checks
the parameterized characteristic polynomials, the arbitrary-seed affine
determinant, the three-suffix determinant, and the exceptional five-bit
eigenvector. It also checks 288 literal carry instances and a carry
mutation that must fail. Expected runtime is a few seconds. The analytic
root bounds and the limiting PSD argument remain in the proof; this
finite evidence does not claim to replace them.
