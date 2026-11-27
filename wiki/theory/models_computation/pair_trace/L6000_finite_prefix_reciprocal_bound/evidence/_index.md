---
name: theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence
desc: "Finite parity, compression and distinct-segment checks support the reciprocal bound."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T00:56:25Z
---

# theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|..]]

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/main.py|main.py]]: ...

[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/verify/_index|verify/]]: Independent focused assessments and retained executable checks of the finite-prefix reciprocal argument.

***

From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/evidence/main.py`.

The full entry point checks the integer exponential certificates, all parity and compression counts through length 14, and the terminal correction on finite distinct orbit segments. It uses exact integers and fractions and the shared tools harness. It has no external inputs or output files and normally takes seconds. Finite execution tests the ingredients; the proof supplies the quantifiers on arbitrary segment length and floor.

Successful execution supplies author evidence and awards no independent tier.
