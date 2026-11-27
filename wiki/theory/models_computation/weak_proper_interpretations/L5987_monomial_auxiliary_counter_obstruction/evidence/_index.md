---
name: theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/evidence
desc: "Exact finite interface checks; the infinite mathematical arguments retain author standing."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:22:20Z
---

# theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/evidence/main.py|main.py]]: ...

***

## Coverage and command

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5987_monomial_auxiliary_counter_obstruction/evidence/main.py` from the
repository root. The same command with `python -O` keeps every obligation
active. The standard repository environment supplies the shared Checker;
all local order, clipping, decoupling and moving-cap tests use exact integers.
All random samples use fixed seeds. Run products go only to ignored `output/`.

The required legs are `lane_checks.py`, `support_census.py`, `identity_checks.py`, `phase_checks.py`.
They test the finite domains and witnesses stated on the owning pages. These
checks do not verify a limit theorem, a whole Collatz claim, or a solver UNSAT
assertion. The required 385-profile list is read from the `necessary_formula.json`
asset of L5985 by repository path. The census pins the 180/30/91/36/48
classification and the three named phase witnesses. No cached success is
an input. Expected runtime is under one minute on an ordinary workstation.
