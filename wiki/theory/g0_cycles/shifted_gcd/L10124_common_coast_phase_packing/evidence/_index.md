---
name: theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/evidence
title: "L10124 executable evidence"
desc: "All contexts through radius three, exact packing constants, full carry identities and sign/multiplier/denominator controls."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T16:22:37Z
---

# L10124 executable evidence

[[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L10124_common_coast_phase_packing/evidence/main.py

The default and `--quick` perform the same complete finite check, normally
in a few seconds. All failed obligations exit nonzero, also under
`python -O`. These are author checks; the universal deductions and exact
scope are in the [proof](../_proof.md). No output file is written.

All contexts through radius three, exact packing constants, full carry identities and sign/multiplier/denominator controls.

The carry checks are also consumed by L10125; the qualified constants do not verify the published logarithm theorem itself. Dependencies are the standard library and tools.
