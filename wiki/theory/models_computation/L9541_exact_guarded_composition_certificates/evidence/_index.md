---
name: theory/models_computation/L9541_exact_guarded_composition_certificates/evidence
desc: "Complete small-word successor, signed-cylinder and rounding checks, the full S4-square row certificate, and source-preserving counterexamples."
tags: []
sources: []
created: 2026-10-28T03:33:10Z
updated: 2026-12-04T04:00:12Z
---

# theory/models_computation/L9541_exact_guarded_composition_certificates/evidence

[[theory/models_computation/L9541_exact_guarded_composition_certificates/_index|..]]

[[theory/models_computation/L9541_exact_guarded_composition_certificates/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/models_computation/L9541_exact_guarded_composition_certificates/evidence/main.py`.
The default invocation reconstructs the complete declared finite checks.
`--quick` reduces ranges where indicated in the script and is not the full
evidence. Every check also runs with Python optimization enabled.

Complete small-word successor, signed-cylinder and rounding checks, the full S4-square row certificate, and source-preserving counterexamples.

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

`util/README.md` describes the files in `util/`.
