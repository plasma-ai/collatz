---
name: theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/evidence
desc: "Exact finite interface checks; the infinite mathematical arguments retain author standing."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:22:20Z
---

# theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/evidence

[[theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/evidence/main.py|main.py]]: ...

***

## Coverage and command

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5989_state_transfer_closure/evidence/main.py` from the
repository root. The same command with `python -O` keeps every obligation
active. The standard repository environment supplies the shared Checker;
the pump checks use exact integers and rational weights scaled to integers.
All random samples use fixed seeds. Run products go only to ignored `output/`.

The required legs are `pump_checks.py`.
They test the finite domains and witnesses stated on the owning pages. These
checks do not verify a limit theorem, a whole Collatz claim, or a solver UNSAT
assertion. The first two rational models are read from L5985's
`evidence/assets/failed_models.json`. Their named segments, reset vectors,
scales and prefix reset times are checked explicitly. The five statistic
witnesses and the two popcount range identities through bit length 139
are reconstructed exactly. No cached success is an input. Expected runtime
is under one minute on an ordinary workstation.
