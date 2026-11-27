---
name: theory/g0_cycles/L2103_positive_height_small_endpoint_return/evidence
desc: "Exact finite checks and scope for L2103."
tags: []
sources: []
created: 2026-10-26T06:48:30Z
updated: 2026-10-26T06:48:30Z
---

# theory/g0_cycles/L2103_positive_height_small_endpoint_return/evidence

[[theory/g0_cycles/L2103_positive_height_small_endpoint_return/_index|..]]

[[theory/g0_cycles/L2103_positive_height_small_endpoint_return/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L2103_positive_height_small_endpoint_return/evidence/main.py` from the repository root.
The entry point selects L2103 in the shared
[[research/g0_cycles/coupled_height_excursions/evidence/_index|coupled-excursion evidence]].
All required inputs are retained there, and every check uses integer or rational arithmetic.
The entry point exits nonzero on failure and keeps its checks under optimized Python.
Its finite scope is stated on the shared evidence page; it does not replace the universal argument.
