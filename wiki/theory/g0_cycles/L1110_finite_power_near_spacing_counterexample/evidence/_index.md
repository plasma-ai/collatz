---
name: theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/evidence
title: "L1110 exact evidence"
desc: "The exact (65,41) all-anchor witness for every power from one through forty, with all source labels and controls."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T19:43:35Z
---

# L1110 exact evidence

[[theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/_index|..]]

[[theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1110_finite_power_near_spacing_counterexample/evidence/main.py
```

The exact (65,41) all-anchor witness for every power from one through forty, with all source labels and controls.

The entry point re-executes the
[[research/g0_cycles/all_anchor_near_spacing/evidence/_index|shared
exact evidence and its retained inputs]], using integers and rational
arithmetic. It imports no private file or discovery code and reads no
cached success. All failures remain active with `python -O`.

Default and `--quick` both retain all coverage for this claim. They omit
only the separate finite minimality census carried by L1109.

The witness checks take a few seconds; the complete finite census takes
about half a minute on a typical development machine. These are author
checks, not independent verification or a Lean warrant. Finite samples
of a uniform algebraic identity do not replace its proof.
