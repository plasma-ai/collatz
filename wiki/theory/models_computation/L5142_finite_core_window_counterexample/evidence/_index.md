---
name: theory/models_computation/L5142_finite_core_window_counterexample/evidence
desc: "Complete integer refutation certificates and fixed controls."
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# theory/models_computation/L5142_finite_core_window_counterexample/evidence

[[theory/models_computation/L5142_finite_core_window_counterexample/_index|..]]

[[theory/models_computation/L5142_finite_core_window_counterexample/evidence/main.py|main.py]]: ...

***

This entry selects the shared fixed-fixture mode. It verifies both entire
integer refutations and the rational, cycle, and residue controls; it omits
the unrelated inverse-family enumerations. Expected runtime is a few seconds.

The entry delegates to
[[research/models_computation/coupled_window_refutation/evidence/_index|the shared exact implementation, retained inputs, and coverage contract]].
Every failed obligation gives a nonzero exit, including under optimized
Python. This is author evidence, not an independent verification record.
