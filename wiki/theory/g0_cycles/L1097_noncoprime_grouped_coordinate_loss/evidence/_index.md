---
name: theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss/evidence
title: "Noncoprime grouped coordinates lose integrality: exact checks"
desc: "Entry point for the relevant shared exact checks; finite coverage is stated explicitly."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T10:57:39Z
---

# Noncoprime grouped coordinates lose integrality: exact checks

[[theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss/_index|..]]

[[theory/g0_cycles/L1097_noncoprime_grouped_coordinate_loss/evidence/main.py|main.py]]: ...

***

Run `main.py` from the repository root with `uv run --no-sync python`.
It re-executes the witnesses section of
[[research/g0_cycles/integer_cycle_divisibility/evidence/_index|the common evidence implementation]], whose contract
states the inputs, runtime, arithmetic, and limitations. It reads no cached
success. The shared implementation is an author check; sharing it does not
provide independent verification.
