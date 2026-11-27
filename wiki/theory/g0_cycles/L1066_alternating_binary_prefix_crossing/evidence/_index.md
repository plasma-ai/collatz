---
name: theory/g0_cycles/L1066_alternating_binary_prefix_crossing/evidence
desc: "Exact literal-word, crossing-residual and control checks for alternating binary prefix carries."
tags: []
sources: []
created: 2026-10-24T19:35:42Z
updated: 2026-10-24T19:35:42Z
---

# theory/g0_cycles/L1066_alternating_binary_prefix_crossing/evidence

[[theory/g0_cycles/L1066_alternating_binary_prefix_crossing/_index|..]]

[[theory/g0_cycles/L1066_alternating_binary_prefix_crossing/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g0_cycles/L1066_alternating_binary_prefix_crossing/evidence/main.py`
from the repository root. Runtime is a few seconds. The driver generates
its exact inputs and uses integer and rational arithmetic. It checks all
admissible zero-or-one-carry pairs at bases $(5,8),(12,20),(41,65)$,
all binary prefix pairs in the stated small mechanical cells, several
nonmechanical bases, and the required sign and multiplier controls.

The input counts describe finite diagnostics. The uniform exclusion
rests on the accompanying proof, not a finite census.
