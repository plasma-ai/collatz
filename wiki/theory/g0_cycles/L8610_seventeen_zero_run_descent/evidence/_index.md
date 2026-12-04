---
name: theory/g0_cycles/L8610_seventeen_zero_run_descent/evidence
desc: "Exact replay of the seven identities, arbitrary-run generators, V7 target and native cycle controls."
tags: []
sources: []
created: 2026-10-27T23:02:02Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L8610_seventeen_zero_run_descent/evidence

[[theory/g0_cycles/L8610_seventeen_zero_run_descent/_index|..]]

[[theory/g0_cycles/L8610_seventeen_zero_run_descent/evidence/main.py|main.py]]: ...

***

The deterministic Python entry point uses exact integer and rational
arithmetic. It checks all seven affine identities, generator paths for
zero runs of lengths 1 through 20, and the complete V7 source and
target, including native valuations, denominator containment, counts,
primitive period and strict block loss. Seven signed and multiplier-five
cycle controls are reconstructed in their native maps.

The seven symbolic identities and their loop composition prove the
all-length statement; the finite run sample alone does not. No
ordinary nontrivial cycle or arbitrary-source coverage is claimed.
Run from the repository root with the command on the claim card.
Runtime is a few seconds or less in the repository Python environment.
