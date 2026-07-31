---
name: g1_tower/L603_collapse_no_cancellation/evidence
desc: |
  The no-cancellation structural sweep copied runnable from the
  source lead's evidence: the theorem's two structural steps and the
  aggregated-orbit nonvanishing swept exhaustively over K <= 3,
  slopes 0..3, intercepts 1..3 — 2,958,876 schedules, 0 orbit-span
  violations, 0 repeated 3-adic valuations inside a level, 0
  vanishing aggregated orbits. main.py runs the sweep and asserts
  its all-green closing line.
tags: []
sources: []
created: 2026-07-31T15:10:00Z
updated: 2026-07-31T15:10:00Z
---

# g1_tower/L603_collapse_no_cancellation/evidence

[[g1_tower/L603_collapse_no_cancellation/_index|..]]

[[g1_tower/L603_collapse_no_cancellation/evidence/main.py|main.py]]: The entry point: runs the sweep with the card's stated box (K <= 3,
slopes 0..3, intercepts 1..3), writes the full text output under
output/, and asserts the process exits 0 with the driver's own
all-green closing status line. Exit 0 = green.

[[g1_tower/L603_collapse_no_cancellation/evidence/no_cancellation_proof.py|no_cancellation_proof.py]]: The no-cancellation theorem's two structural steps swept exhaustively
over `K <= 3`, slopes 0..3, intercepts 1..3 — 2,958,876 schedules, 0
orbit-span violations, 0 repeated 3-adic valuations inside a level, 0
vanishing aggregated orbits.

***

The driver is copied runnable, byte-identical, from the source lead's
evidence
(`math/spine_potential/L527_g1_tower_kill/leads/theta_reach_boundary/evidence/`).
`main.py` runs it at the card's stated box
(`--kmax 3 --slope 3 --intercept 3`), writes the full text output
under `output/`, and asserts both the exit code and the driver's own
all-green closing line — the driver computes that line from its sweep
counters (orbit-span violations, repeated in-level 3-adic valuations,
vanishing aggregated orbits, all required zero) and prints its
violation form otherwise. The sweep is finite evidence for the
theorem's structural steps, never the theorem.
