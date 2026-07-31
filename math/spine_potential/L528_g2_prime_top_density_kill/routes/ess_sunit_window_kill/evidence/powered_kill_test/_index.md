---
name: spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/powered_kill_test
desc: |
  The scale-relative kill test with detection power: over all 88
  (rung × sign) cells of the b=0 sweep to K<=200000 — including the
  D'=1 pair the other probes skip — the excess of each windowed
  minimum's deficit over the equidistribution prediction is tested
  against a Bonferroni alarm level of log2(88)+10 = 16.45 bits.
  Worst observed excess 5.89 bits: NO ALARM. Exit 0; ~20 s.
tags: []
sources: []
created: 2026-07-31T05:30:00Z
updated: 2026-07-31T05:30:00Z
---

# spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/powered_kill_test

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/routes/ess_sunit_window_kill/evidence/powered_kill_test/main.py|main.py]]: Re-derives every windowed minimum from scratch (no artifact is
read) and exits 0 iff no cell trips the alarm. Exits 1 on alarm —
the route's kill condition firing.

***

Why this leg exists: the census probes test the kill condition with a
fixed absolute 2^64 cut, which has essentially no power past rung 8
(the expected count of sub-threshold events falls double-exponentially
with the conductor). This statistic is scale-relative — deficit :=
bits(D) − bits(y_min) against log2(N) — with the per-cell uniform tail
P(excess ≥ x) ≤ 2^{−x}, so an anomaly of the shape the route's kill
condition names ("a recurring small value at large rungs") would trip
it anywhere in the K ≤ 200000 range. The alarm level is
Bonferroni-honest over the 88 tested cells (family-wise false-alarm
probability ≤ 2^{−10}); the log2 lower bounds used in the excess are
outward-rounded, so the excess is an upper bound — conservative in the
alarm direction.
