---
name: spine_potential/L526_no_nontrivial_t_cycles/routes/area3_staircase_package/evidence/j5_box_partition
desc: |
  Partition provenance of the j=5 residual box: the 2,560-row box
  belongs to the three-units partition (85,280 total under size factor
  8); the unit-plus-magnitude-2 partition holds 6,560 configurations at
  j=5 and closes EMPTY under the D'/D'' union (848/1/5,711 split, zero
  residual, zero direct hits).
tags: []
sources: []
created: 2026-07-30T00:26:53Z
updated: 2026-07-30T00:27:33Z
---

# spine_potential/L526_no_nontrivial_t_cycles/routes/area3_staircase_package/evidence/j5_box_partition

[[spine_potential/L526_no_nontrivial_t_cycles/routes/area3_staircase_package/evidence/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/routes/area3_staircase_package/evidence/j5_box_partition/area3_lib.py|area3_lib.py]]: Frozen local dependency: word/collapse/certificate primitives for the level-5 enumeration.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/area3_staircase_package/evidence/j5_box_partition/partition.py|partition.py]]: Exhaustive enumeration of both multi-seam partitions at j = 5 with the D-prime/D-double-prime certificate union; exact integers only.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/area3_staircase_package/evidence/j5_box_partition/residual_rows.tsv|residual_rows.tsv]]: The 2,560 three-units residual rows with their per-row certificate outcomes.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/area3_staircase_package/evidence/j5_box_partition/result.json|result.json]]: Machine-readable counts: P1 85,280/2,560 residual; P2 6,560/0 residual; zero hits.

[[spine_potential/L526_no_nontrivial_t_cycles/routes/area3_staircase_package/evidence/j5_box_partition/run.stdout|run.stdout]]: Captured exact-run output of partition.py.

***

Exhaustive exact enumeration of both multi-seam area-3 partitions at
level 5 under the corrected attribution law established at j = 6.
`partition.py` (with the frozen local dependency `area3_lib.py`)
enumerates P1 (three distinct unit seams) and P2 (unit plus distinct
magnitude-2 seam), tests the union of staircase certificates from both
collapse systems, and writes the residual rows to `residual_rows.tsv`.
Counts: P1 85,280 total / 2,560 residual (the recorded box); P2 6,560
total / zero residual. Zero divisibility hits and zero
nonvanishing-witness failures in either partition.
