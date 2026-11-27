---
name: theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail/evidence
desc: "Exact finite interface checks; the infinite mathematical arguments retain author standing."
tags: []
sources: []
created: 2026-10-27T15:00:00Z
updated: 2026-10-27T15:22:20Z
---

# theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail/evidence

[[theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail/evidence/main.py|main.py]]: ...

***

## Coverage and command

Run `uv run --no-sync python wiki/theory/models_computation/weak_proper_interpretations/L5988_negative_cycle_reset_tail/evidence/main.py` from the
repository root. The same command with `python -O` keeps every obligation
active. The standard repository environment supplies the shared Checker;
all checked reset and tail identities use exact integer arithmetic.
All random samples use fixed seeds. Run products go only to ignored `output/`.

The required leg is `reset_checks.py`: 112 maps in dimensions 1 through 7,
including 84 with positive zero edges, with 1792 actual high-prefix edges.
The inputs are constructed deterministically from the stated path potentials.
These
checks do not verify a limit theorem, a whole Collatz claim, or a solver UNSAT
assertion. No cached success is an input. Expected runtime is under one
minute on an ordinary workstation.
