---
name: theory/models_computation/L7706_fixed_window_coboundary_rigidity/evidence
title: "Finite multiplication-graph checks"
desc: "Exact modular graph ranks calibrate the fixed-window proof in twelve finite widths."
tags: []
sources: []
created: 2026-10-27T12:10:11Z
updated: 2026-10-27T12:10:43Z
---

# Finite multiplication-graph checks

[[theory/models_computation/L7706_fixed_window_coboundary_rigidity/_index|..]]

[[theory/models_computation/L7706_fixed_window_coboundary_rigidity/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L7706_fixed_window_coboundary_rigidity/evidence/main.py
```

The default and `--quick` run the same twelve graph equations: binary widths
one through seven and ternary widths one through five. Integer elimination
modulo the prime 1000003 gives a lower bound on rational rank. The explicit
constant-plus-coboundary family in the
[[theory/models_computation/L7706_fixed_window_coboundary_rigidity/_proof|written proof]]
supplies the matching upper bound, giving weight-space dimensions
\(b^{k-1}\). The prime is checked by trial division.

The checker uses the repository environment, needs no input assets, writes
nothing, and runs in a few seconds. Every obligation remains active under
`python -O`. These are author diagnostics of the finite equations; they do
not extrapolate to all widths or provide independent verification.
