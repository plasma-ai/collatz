---
name: theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/evidence
desc: "Exact rational cycles, positive prefix witnesses, bounded valuation margins and full-prefix reconstruction for L1406."
tags: []
sources: []
created: 2026-10-24T20:45:00Z
updated: 2026-10-24T21:07:24Z
---

# theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/evidence

[[theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/_index|..]]

[[theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/theory/models_computation/pair_trace/L1406_prefix_coefficient_obstruction/evidence/main.py`.

The full deterministic check uses exact integers and fractions. It checks
eps=1/10,1/5,1/2 at bit lengths 4000 and 10000, the explicit return
identity, the unequal-frequency shadow and retained words, the Y-side
valuation mismatch at the splice, the modulus 3^13 repair, and full-prefix
reconstruction for starts 1 through 4096. No external input or output file
is used; the run takes a few seconds. Finite examples do not establish
the asymptotic contraction or continuity arguments independently.
