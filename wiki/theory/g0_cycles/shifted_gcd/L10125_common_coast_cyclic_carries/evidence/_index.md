---
name: theory/g0_cycles/shifted_gcd/L10125_common_coast_cyclic_carries/evidence
title: "L10125 executable evidence"
desc: "Complete cyclic carries at four radii and compressed rational controls with opposite minimum signs and a cross-depth jump."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T16:22:37Z
---

# L10125 executable evidence

[[theory/g0_cycles/shifted_gcd/L10125_common_coast_cyclic_carries/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10125_common_coast_cyclic_carries/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10125_common_coast_cyclic_carries/evidence/main.py

The default and `--quick` perform the same complete finite check, normally
in a few seconds. All failed obligations exit nonzero, also under
`python -O`. These are author checks; the universal deductions and exact
scope are in the [proof](../_proof.md). No output file is written.

Complete cyclic carries at four radii and compressed rational controls with opposite minimum signs and a cross-depth jump.

The first leg replays L10124's shared context and carry checker. The local leg reads `assets/sign_counts.json`, a continued-fraction witness, and independently certifies its logarithmic interval and minimum bounds. It never constructs enormous integer powers. Dependencies are the standard library and tools.
