---
name: theory/models_computation/L9539_discounted_record_kernel_bridge/evidence
desc: "Exact rational record kernels through endpoint 2048, native valuation-reset paths and preserved multiplier-three-minus and multiplier-five-plus cycles."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-10-28T03:33:10Z
---

# theory/models_computation/L9539_discounted_record_kernel_bridge/evidence

[[theory/models_computation/L9539_discounted_record_kernel_bridge/_index|..]]

[[theory/models_computation/L9539_discounted_record_kernel_bridge/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L9539_discounted_record_kernel_bridge/evidence/main.py`.
The default invocation reconstructs the complete declared finite checks.
`--quick` reduces ranges where indicated in the script and is not the full
evidence. Every check also runs with Python optimization enabled.

Exact rational record kernels through endpoint 2048, native valuation-reset paths and preserved multiplier-three-minus and multiplier-five-plus cycles.

Shared exact arithmetic is retained beside L9541 at
`wiki/theory/models_computation/L9541_exact_guarded_composition_certificates/evidence/util/`.
Its cylinder rows retain the original source and actual image. These finite
checks do not establish an asymptotic survivor floor, general path coverage,
a uniform kernel estimate, or boundedness. No solver timeout is a verdict.

Dependencies are the repository Python environment and standard-library exact
integer/rational arithmetic; no external solver or compiler is needed for
the default check. Expected runtime is under a minute per entry point on a
typical development host, with the complete row and bounded-cylinder checks
the largest. Accepted inputs in `assets/`, where present, are reconstructed
and compared by the checker rather than trusted as cached successes.
