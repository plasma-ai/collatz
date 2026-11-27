---
name: theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/evidence
desc: "Exact modular progressions, six-step positive witnesses, and compensated-energy identities for L1407."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T21:07:24Z
---

# theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/evidence

[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/_index|..]]

[[theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/pair_trace/L1407_minimum_clock_obstruction/evidence/main.py`.

The full deterministic check uses exact integers and fractions. It checks
the progression K=15154 modulo 16384 at three values, the closed-form
reachable state, every six-step affine and valuation comparison, and the
beta=0 maximum. It also checks the quadratic transition identity on 1000
positive adjacent starts through 30 steps, terminal invariance, run-end
products and revelation coordinates. No floating logarithms, external
inputs or output files are used. The run takes a few seconds. The
universal all-horizon conclusion uses the written modular lifting proof.
