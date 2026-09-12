---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence
desc: |
  Machine evidence for L369: certified integer constants from
  directed-rounding series (the floor, floor(T' 2^220) bit-for-bit,
  200 tie-audited band edges), the candidate census on two
  independent enumeration geometries with exact whole-slice
  accounting at every rung, complete DIP/BUDGET kill runs of the
  2^50 and 2^54 slices, the small-cell positive control, and a
  depth-cap mutation control.
tags: []
sources: []
created: 2026-07-23T18:04:40Z
updated: 2026-09-12T04:28:47Z
---

# theory/g0_cycles/L369_corner_slice_2e58/evidence

[[theory/g0_cycles/L369_corner_slice_2e58/_index|..]]

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/_index|bounded_scanner/]]: Exact C/GMP DIP/BUDGET scanner and separate Python checker for the complete
2^50 and 2^54 corner slices. Retained per-candidate witnesses replay forced
orbits; distinct enumeration geometries check exact coverage and whole-slice
accounting. No 2^58 or 2^60 kill scan is included.

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/_index|symbolic_certificates/]]: Forced-prefix DIP/BUDGET partitions of the complete retained 2^50 and
2^54 corner slices, with a binary-refinement producer, separate exact
checker and planted-fault controls. Both residual occupancies are zero;
161 and 37027 certificate objects represent 332 and 581384 candidates.
No larger exclusion or tier is asserted.

***

Run `python3 main.py` (or `--full` for the 2^54 slice kill); exit 0
= green.
