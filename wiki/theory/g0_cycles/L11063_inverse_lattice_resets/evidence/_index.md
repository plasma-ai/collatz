---
name: theory/g0_cycles/L11063_inverse_lattice_resets/evidence
desc: "Exact words and executable checks for the inverse-lattice reset table, ordinary local transport, complete rational seams and native controls."
tags: []
sources: []
created: 2026-10-29T04:58:58Z
updated: 2026-10-29T05:01:24Z
---

# theory/g0_cycles/L11063_inverse_lattice_resets/evidence

[[theory/g0_cycles/L11063_inverse_lattice_resets/_index|..]]

[[theory/g0_cycles/L11063_inverse_lattice_resets/evidence/main.py|main.py]]: ...

***

Run [main.py](main.py) from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11063_inverse_lattice_resets/evidence/main.py

Inputs are [assets/targets.json](assets/targets.json) and the retained
literal template at
`wiki/theory/g0_cycles/L11060_anticycle_conductor_resonance/evidence/assets/template.json`.
The checker uses standard-library exact integers and rational arithmetic,
runs in a few seconds, and writes no files. It checks all eight positive
words, the affine equations, both ordinary source lattices on explicit
local blocks, target valuations, selected complete rational cyclic seams
and native signed/multiplier control cycles. Every failure is active under
Python optimization.

The arbitrary-order conclusion is the reset-map argument in the owning
proof, not an extrapolation from finite controls. The selected rational
sources remain nonordinary. No source census, independent verification
or general half-target supplier is claimed.
