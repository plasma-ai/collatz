---
name: theory/models_computation/L1002_conditional_height_phase_observation/evidence
desc: "Exact finite coefficients, composition counts and restart witnesses supporting the analytic conditional-height argument."
tags: []
sources: []
created: 2026-10-24T21:00:00Z
updated: 2026-10-24T21:03:34Z
---

# theory/models_computation/L1002_conditional_height_phase_observation/evidence

[[theory/models_computation/L1002_conditional_height_phase_observation/_index|..]]

[[theory/models_computation/L1002_conditional_height_phase_observation/evidence/main.py|main.py]]: ...

***

Run `main.py` from this folder or by its repository-relative path.
Both modes run the complete declared scope. `util/certificates.py`
constructs the coefficients and computes the counts from the definitions.
Failed obligations raise exceptions even under optimized Python.
The driver uses `Checker` and writes only disposable output under
`output/`.

The exact checks cover 21,972 arbitrary-gap coefficient or height-edge
fixtures, good-base counts for every allowed height at
$m=8,16,32,64$, and one-defect coefficients through $m=256$.
An exact small tree-orbit example verifies the distinction between that
operator and the full fiber. Five common-frequency restart witnesses
at $n=64,128,256,512,1024$ support the separately stated
[[research/models_computation/height_preserving_phases/restart_costs|local-payment
counterexample]]. All parameters and constructors are in the code.

Twenty-four complex averages are floating diagnostics with tolerance
checks. They warrant no infinite inequality. The claim's proof is
analytic, including the good-base bound for all dyadic $m\geq8$.
