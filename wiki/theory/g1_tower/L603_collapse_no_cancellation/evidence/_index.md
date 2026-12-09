---
name: theory/g1_tower/L603_collapse_no_cancellation/evidence
desc: |
  No-cancellation structural sweep run from the source lead's evidence: checks
  orbit-span, pairwise distinct per-residue 3-adic valuations within a level
  (from the refuted v_3 proof), and aggregated-orbit nonvanishing exhaustively
  over K <= 3, slopes 0..3, intercepts 1..3 (2,958,876 schedules: 0 violations
  of each). Does not test the replacement proof's 2-adic face order or
  two-level extrema. main.py runs the sweep and asserts its passing closing
  line.
tags: []
sources: []
created: 2026-07-31T15:10:00Z
updated: 2026-12-09T05:59:14Z
---

# theory/g1_tower/L603_collapse_no_cancellation/evidence

[[theory/g1_tower/L603_collapse_no_cancellation/_index|..]]

[[theory/g1_tower/L603_collapse_no_cancellation/evidence/main.py|main.py]]: ...

***

The driver lives in the source lead's evidence
(`wiki/theory/g1_tower/L602_quasi_affine_reach_package/derivation/evidence/`);
`main.py` runs it there by relative path, so the program has one home.
`main.py` runs it at the card's stated box
(`--kmax 3 --slope 3 --intercept 3`), writes the full text output
under `output/`, and asserts both the exit code and the driver's own
all-green closing line — the driver computes that line from its sweep
counters (orbit-span violations, repeated in-level 3-adic valuations,
vanishing aggregated orbits, all required zero) and prints its
violation form otherwise. The sweep is finite evidence, never the
theorem, and it is blind to the replacement proof's two structural legs
(the strict 2-adic face order and the two-level boundary extrema).
