---
name: theory/models_computation/annular_gluing/L5009_finite_core_record_growth/evidence
title: "Exact integer refutation evidence for L5009"
desc: "Complete positive-integer G3 certificates, including full endpoint horizons, positive defect and core avoidance."
tags: []
sources: []
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T13:28:19Z
---

# Exact integer refutation evidence for L5009

[[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/_index|..]]

[[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/evidence/main.py|main.py]]: ...

***

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5009_finite_core_record_growth/evidence/main.py

The local entry runs the fixed certificate mode of
[[research/models_computation/coupled_window_refutation/evidence/_index|the shared integer-refutation evidence]].
It checks both complete actual integer prefixes, all three horizons and
their exits, the positive defects, core avoidance and strict failed
rate-three inequalities. Two exact implementations agree, and a corrupted
valuation is rejected. Runtime is normally a few seconds; only integers,
Fraction and the project environment are required. The mode omits the
inverse-graft family enumeration, which is not needed by this refutation.

The separate
[[research/models_computation/annular_gluing/finite_horizon/evidence/_index|finite-horizon evidence]]
retains the original finite forest and conditional-consumer arithmetic.
Those successful finite tests do not contradict the explicit counterexamples
or establish the universal assertion.
