---
name: theory/g0_cycles/L2443_one_defect_interspersed_exclusion/evidence
desc: "Exact logarithm enclosures and exhaustive integer valley inversion, including unrestricted intermediate heights."
tags: []
sources: []
created: 2026-10-27T14:52:14Z
updated: 2026-10-27T14:52:14Z
---

# theory/g0_cycles/L2443_one_defect_interspersed_exclusion/evidence

[[theory/g0_cycles/L2443_one_defect_interspersed_exclusion/_index|..]]

[[theory/g0_cycles/L2443_one_defect_interspersed_exclusion/evidence/main.py|main.py]]: ...

***

Run `main.py` with `uv run --no-sync python -O` from the repository root.
The full check and `--quick` have identical coverage and take a few seconds.
The program verifies all exposed reduction constants, reconstructs the
minimum census, and checks every eligible valley in the proved interval.
It also checks literal replay, the four comparison cycles, and ordinary
open paths with unbounded construction parameters. Those finite samples
check the stated construction; the proof establishes its arbitrary length.
L2921 is an explicit premise, not independently reverified here.
