---
name: research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness/evidence
title: "Source-flatness evidence"
desc: "Exact lattice identities, ordinary controls, Fibonacci lifts and terminal-clock diagnostics."
tags: []
sources: []
created: 2026-10-28T23:25:01Z
updated: 2026-10-28T23:25:01Z
---

# Source-flatness evidence

[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness/_index|..]]

[[research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python wiki/research/cofactor_approximation/kernel_selection/width_repair/normal_indices/source_flatness/evidence/main.py
~~~

The same entry point works under python -O. It reconstructs the finite
fixtures deterministically, uses the adjacent width-kernel helper and
the maintained companion evaluator, and writes disposable results to
output/. It checks 45 fixed-width transitions, 155 balanced transitions,
ten shortest dual certificates, six Fibonacci lifts, 66 primitive-height
diagnostics and eight completed-clock margins. Its finite sources do not
establish universal selection, exclusion or convergence.
