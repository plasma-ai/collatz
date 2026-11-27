---
name: theory/models_computation/L5140_finite_inverse_window_grafts/evidence
desc: "Complete fixed-tail inverse-family replay."
created: 2026-10-26T11:57:37Z
updated: 2026-10-26T11:57:37Z
---

# theory/models_computation/L5140_finite_inverse_window_grafts/evidence

[[theory/models_computation/L5140_finite_inverse_window_grafts/_index|..]]

[[theory/models_computation/L5140_finite_inverse_window_grafts/evidence/main.py|main.py]]: ...

***

The default enumerates both full fixed-tail families, with expected runtime
about three minutes. The --quick mode checks fixed fixtures only and does
not enumerate those families.

The entry delegates to
[[research/models_computation/coupled_window_refutation/evidence/_index|the shared exact implementation, retained inputs, and coverage contract]].
Every failed obligation gives a nonzero exit, including under optimized
Python. This is author evidence, not an independent verification record.
