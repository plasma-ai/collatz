---
name: theory/g1_tower/L603_collapse_no_cancellation/evidence
desc: |
  The no-cancellation structural sweep, run from its home in the
  source lead's evidence: the orbit-span step, pairwise distinct
  per-residue 3-adic valuations inside a level (a step of the refuted
  v_3 proof) and the aggregated-orbit nonvanishing swept exhaustively
  over K <= 3, slopes 0..3, intercepts 1..3 — 2,958,876 schedules, 0
  orbit-span violations, 0 repeated 3-adic valuations inside a level,
  0 vanishing aggregated orbits; it does not check the replacement
  proof's 2-adic face order or two-level extrema. main.py runs the
  sweep and asserts its all-green closing line.
tags: []
sources: []
created: 2026-07-31T15:10:00Z
updated: 2026-10-07T22:39:27Z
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
