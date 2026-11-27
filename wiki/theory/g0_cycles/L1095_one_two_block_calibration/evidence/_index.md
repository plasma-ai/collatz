---
name: theory/g0_cycles/L1095_one_two_block_calibration/evidence
title: "Block-height calibration excludes m=1 and m=2: exact checks"
desc: "Entry point for the relevant shared exact checks; finite coverage is stated explicitly."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T10:57:39Z
---

# Block-height calibration excludes m=1 and m=2: exact checks

[[theory/g0_cycles/L1095_one_two_block_calibration/_index|..]]

[[theory/g0_cycles/L1095_one_two_block_calibration/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
It re-executes the blocks section of
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the common evidence implementation]], whose contract
states the inputs, runtime, arithmetic, and limitations. It reads no cached
success. The shared implementation is an author check; sharing it does not
provide independent verification.
