---
name: research/models_computation/nonlinear_divisibility_reserves/finite_windows/evidence
title: "Exact finite-window and joint-observation evidence"
desc: "Exact native windows, controls, reset-state climbs, guarded counterexamples and conditional block-prefix checks with all inputs retained."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T02:54:22Z
---

# Exact finite-window and joint-observation evidence

[[research/models_computation/nonlinear_divisibility_reserves/finite_windows/_index|..]]

[[research/models_computation/nonlinear_divisibility_reserves/finite_windows/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/finite_windows/evidence/main.py
```

Default and `--quick` execute the same complete checks, taking seconds
to tens of seconds. All checks remain active under `python -O`. Inputs
resolve relative to the files. Only the repository environment, Python
integers/Fraction, the L9883 machine tables and the retained odd-core
readout are used; no optimizer, external archive, network or stopping
oracle is required. Disposable products go only to ignored `output/`.

`assets/inputs.json` retains the precise core and climb sources. The
programs reconstruct the prescribed parity cylinders, full canonical
states, all real quotients and exact rational mantissa covers. The
finite counts are 36 plain climbs, all 20916 reset states, 24 reset
climbs, all 1364 odd units 5..4095 at each of five window scales,
272 specified core inputs, all 216 native sources including 191 packet
edges, four signed/quinary cycles, three failed guard/closure repairs,
27 adjacent-record climbs with 171 core edges, three native block-prefix
criteria and 11 power-linked creation inputs. The fixture comparison
checks the original sources, not a cached success banner.

The mathematical owners are
[[theory/models_computation/L9925_linear_window_blindness/_index|L9925 for the linear-window obstruction]],
[[theory/models_computation/L9926_finite_successor_local_obstruction/_index|L9926 for joint local successor records]],
[[theory/models_computation/L9927_quadratic_window_core_reserve/_index|L9927 for the total window and exact remaining inequality]],
and [[theory/models_computation/L9928_window_block_prefix_bounds/_index|L9928 for the three conditional prefix bounds]].
Their proofs, not the finite examples, establish the stated whole-domain
reductions. Global payment of F_2 is unproved; most passing windows
already include a terminated orbit. This is author evidence, not
independent examination or a formal proof.
