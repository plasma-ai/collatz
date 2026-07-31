---
name: spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/baseline_b0
desc: |
  The original 43-rung exact b=0 probe, preserved byte-for-byte: per
  consecutive rung pair on the spine to K <= 200,000, sweeps the
  bit-length + 16 offset window of the doubling walk (both signs) and
  prints the minimum's bit length against the conductor's. Skips the
  one rung pair with D' = 1 (declared). Exit 0; ~2 min.
tags: []
sources: []
created: 2026-07-31T05:30:00Z
updated: 2026-07-31T05:30:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/baseline_b0

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/baseline_b0/main.py|main.py]]: The preserved baseline leg (stdlib, deterministic): prints rung
data with the windowed minimum's bit length and realizing offset at
each of 43 consecutive rung pairs. Exits 0.

***

The run's shape at the extremes: rungs (8,5), (11,7), (19,12) carry
small minima (bits 1, 3, 6 — the finite exceptional prefix, each a
nondegenerate 5-term identity); the largest rungs carry minima within
~20 bits of the conductor — the extreme-value tracking
bits(D) − O(log window) the route's candidate theorem predicts.
Declared scope narrowing: the `if D0>1` guard skips the rung pair
((3,2),(5,3)), the only pair with D′ = 1, so this leg scans 43 of the
44 consecutive pairs; the skipped pair is covered by the powered kill
test and by the degeneracy leg's grid.
