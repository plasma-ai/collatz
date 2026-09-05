---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/corner_integrality_path/evidence
desc: |
  Machine evidence for the corner-window map: the weakest-joint
  probe -- exact-arithmetic seam checks that the held links' fence
  conditions compose (the exponent dictionary, the closing price
  against its printed brackets, the window against the price, the
  map-convention seam, the cycle equation at the trivial cycle).
tags: []
sources: []
created: 2026-07-28T14:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/corner_integrality_path/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/corner_integrality_path/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/corner_integrality_path/evidence/main.py|main.py]]: ...

***

`main.py` is the map's weakest-joint probe: it does not re-prove any
cited row -- it checks, in exact integer arithmetic, that the seams
between the held links compose as the map claims. Standard library/_index.md
only, deterministic, seconds; exit 0 = every seam check passes;
writes `output/results.json`. A failure is a defect in the map,
never in the cited rows.
