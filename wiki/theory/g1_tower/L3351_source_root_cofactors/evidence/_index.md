---
name: theory/g1_tower/L3351_source_root_cofactors/evidence
desc: Recomputed root cofactors, Gram determinants, source pencils, normal-cut transport and exact signed-energy witnesses on the two control maps.
tags: []
sources: []
created: 2026-10-27T08:10:00Z
updated: 2026-10-27T08:27:20Z
---

# theory/g1_tower/L3351_source_root_cofactors/evidence

[[theory/g1_tower/L3351_source_root_cofactors/_index|..]]

[[theory/g1_tower/L3351_source_root_cofactors/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python -O wiki/theory/g1_tower/L3351_source_root_cofactors/evidence/main.py`.
The sources are 3x+1 seeds 27 and 97, 5x+1 seed 7, and 3x-1 seed 17.
The cofactor grid uses normal orders 1--12 and 24; the pencil grid
uses orders 1--13 and three bank values. The optional `--quick` run
omits cut 24. Runtime is a few seconds.

The driver imports the retained exact arithmetic utilities from L3350.
It compares maximal cofactors with an independently computed complete
integer kernel, reconstructs both neighboring determinants, and checks
the signed normal-cut recurrence with its primitive scale. It reproduces
the rational seed-27 witnesses directly. Zero cyclic determinants are
not credited as normal cuts. No finite sign or margin is extrapolated.
