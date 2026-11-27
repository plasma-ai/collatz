---
name: theory/models_computation/L5833_symbolic_odd_run_capture/evidence
desc: "Exact zero-head identities, guarded integer replays, cofactor residues, delayed stems, and native controls."
tags: []
sources: []
created: 2026-10-27T17:05:00Z
updated: 2026-10-27T17:05:09Z
---

# theory/models_computation/L5833_symbolic_odd_run_capture/evidence

[[theory/models_computation/L5833_symbolic_odd_run_capture/_index|..]]

[[theory/models_computation/L5833_symbolic_odd_run_capture/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L5833_symbolic_odd_run_capture/evidence/main.py`.
Inputs and witnesses are embedded in the entry point. It checks exact
fractions and integer guards, replays both sides of concrete certificates,
and verifies the modular calculations used in the infinite families.
The written proof establishes the unbounded implications; the finite tests
do not assert universal tail or original coverage. Guard checks remain
active under Python optimization.
