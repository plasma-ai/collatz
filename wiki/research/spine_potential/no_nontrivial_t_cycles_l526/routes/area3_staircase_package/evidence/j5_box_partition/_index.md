---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/area3_staircase_package/evidence/j5_box_partition
desc: |
  Partition provenance of the j=5 residual box: the 2,560-row box
  belongs to the three-units partition (85,280 total under size factor
  8); the unit-plus-magnitude-2 partition holds 6,560 configurations at
  j=5 and closes EMPTY under the D'/D'' union (848/1/5,711 split, zero
  residual, zero direct hits).
tags: []
sources: []
created: 2026-07-30T00:26:53Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/area3_staircase_package/evidence/j5_box_partition

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/area3_staircase_package/evidence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/area3_staircase_package/evidence/j5_box_partition/area3_lib.py|area3_lib.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/area3_staircase_package/evidence/j5_box_partition/partition.py|partition.py]]: ...

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/area3_staircase_package/evidence/j5_box_partition/residual_rows.tsv|residual_rows.tsv]]: ...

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

The Python scripts in this subdirectory are archived research probes with no
`main.py` or `# evidence: entry` declaration and are not run by
`collatz evidence`.
