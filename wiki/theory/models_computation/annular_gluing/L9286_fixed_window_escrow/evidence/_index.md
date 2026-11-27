---
name: theory/models_computation/annular_gluing/L9286_fixed_window_escrow/evidence
title: "L9286 executable evidence"
desc: "Reconstruct the exact counterexamples from exact retained inputs."
tags: []
sources: []
created: 2026-10-28T02:33:48Z
updated: 2026-10-28T02:33:48Z
---

# L9286 executable evidence

[[theory/models_computation/annular_gluing/L9286_fixed_window_escrow/_index|..]]

[[theory/models_computation/annular_gluing/L9286_fixed_window_escrow/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9286_fixed_window_escrow/evidence/main.py

This entry point selects the L9286 checks in the
[[research/models_computation/annular_gluing/coupled_payment/evidence/_index|shared evidence owner]], which documents
all inputs, ranges, resource expectations and mathematical limits. It returns
nonzero on failure. Finite checks do not establish untested universal claims
or an independent verification tier.
