---
name: theory/models_computation/L11233_finite_native_ge_root_credit/evidence
title: "Exact finite-range constants"
desc: "Integer-power comparisons for the row-space interval, endpoint contradiction and physical root bit range."
tags: []
sources: []
created: 2026-10-29T07:57:21Z
updated: 2026-10-29T07:57:21Z
---

# Exact finite-range constants

[[theory/models_computation/L11233_finite_native_ge_root_credit/_index|..]]

[[theory/models_computation/L11233_finite_native_ge_root_credit/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/L11233_finite_native_ge_root_credit/evidence/main.py`.
The runtime is a few seconds or less. Python integers check both endpoint
inequalities for the concave forcing function, the endpoint contradiction,
the geometric-norm factor and the source bit-range conversion. All
parameters are specified in the proof and in the entry point. There are
no external inputs or cached mathematical outputs.

The general implication from these comparisons to exclusion of every
such binary prefix is the written proof. This entry point checks its
large exact constants, not that mathematical implication.
