---
name: theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/evidence
title: "Evidence"
desc: "Integrality classes, physical replay, shape cycles and convergent words."
tags: []
sources: []
created: "2026-10-28T00:00:00Z"
updated: 2026-10-28T12:37:50Z
---

# Evidence

[[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/_index|..]]

[[theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python
wiki/theory/g0_cycles/shifted_gcd/L10120_common_coast_normal_form/evidence/main.py`
from the repository root. Runtime is a few seconds. Both modes check the
unique integrality class, the map Psi and the valuation coupling for every
coast 0 through 199 and coasts 400 and 1000, on three lifts and three
off-class neighbours each. They replay the physical witnesses and
repetitions retained in the evidence assets of L10117 through Psi, verify
the three explicit shape cycles, and check the coast counts of the
convergent construction on the upper convergents of log2(3) with
denominator below 200000. The proof supplies the general convergent
argument and the floor comparison. No exclusion of a Psi-cycle follows.
