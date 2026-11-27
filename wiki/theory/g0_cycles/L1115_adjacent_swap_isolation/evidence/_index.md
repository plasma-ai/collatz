---
name: theory/g0_cycles/L1115_adjacent_swap_isolation/evidence
desc: "Checks all cyclic adjacent swaps of the named long path and six controls, all canonical interval lifts, and absence of every swap edge in the complete 192-start (35,20) family."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T22:04:04Z
---

# theory/g0_cycles/L1115_adjacent_swap_isolation/evidence

[[theory/g0_cycles/L1115_adjacent_swap_isolation/_index|..]]

[[theory/g0_cycles/L1115_adjacent_swap_isolation/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1115_adjacent_swap_isolation/evidence/main.py`
from the repository root. It invokes the `swaps` section of the
phase-sensitive driver. Checks all cyclic adjacent swaps of the named long path and six controls, all canonical interval lifts, and absence of every swap edge in the complete 192-start (35,20) family.

Arithmetic is exact. Runtime is normally seconds, below 1 GiB. The full
domain is the default and `--quick` makes no reduction. The guards remain
active under Python optimization and failures exit nonzero. Universal
assertions rest on the displayed proof; these finite checks are not an
independent review. No private input or cached output is read.
