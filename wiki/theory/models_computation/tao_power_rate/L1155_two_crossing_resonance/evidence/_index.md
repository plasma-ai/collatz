---
name: theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/evidence
title: "Exact two-crossing resonance witnesses"
desc: "Eight retained near-power pairs checked for common-frequency entries, maximal corners and an actual two-mark word."
tags: []
sources: []
created: "2026-10-24T13:14:20Z"
updated: 2026-10-24T13:14:24Z
---

# Exact two-crossing resonance witnesses

[[theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/_index|..]]

[[theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/evidence/main.py|main.py]]: ...

***

The [input asset](assets/convergents.json) retains eight near-power pairs found by continued-fraction exploration and their expected depths, entries and tops. The checker uses only integers and reconstructs the frequency and finite word directly; no discovery search, numerical logarithm or private file is required. It verifies the finite examples, not the infinite Dirichlet argument. Quick mode retains the smallest and largest displayed levels. Runtime is a few seconds.

From the repository root:

    uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L1155_two_crossing_resonance/evidence/main.py

All failures produce a nonzero exit, including under optimized Python. These are author checks, not independent review.
