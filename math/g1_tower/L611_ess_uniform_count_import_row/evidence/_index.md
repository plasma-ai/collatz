---
name: g1_tower/L611_ess_uniform_count_import_row/evidence
desc: |
  Runnable checks for the ESS/E-G import row: manifest and source
  digests, exact count-constant instantiations, normalized real-hop
  instances, nondegeneracy scans, and planted wrong-sign/rank controls.
tags: []
sources: []
created: 2026-07-30T07:20:00Z
updated: 2026-07-30T07:30:18Z
---

# g1_tower/L611_ess_uniform_count_import_row/evidence

[[g1_tower/L611_ess_uniform_count_import_row/_index|..]]

[[g1_tower/L611_ess_uniform_count_import_row/evidence/main.py|main.py]]: ...

[[g1_tower/L611_ess_uniform_count_import_row/evidence/results.json|results.json]]: ...

***

The driver uses only the Python standard library and exact integer or
`fractions.Fraction` arithmetic.  It does not prove the imported
theorems.  It always checks the manifest and the tracked ESS source;
`--frozen` verifies all three source files.  `--output` changes the
destination, which otherwise defaults beside the driver.
