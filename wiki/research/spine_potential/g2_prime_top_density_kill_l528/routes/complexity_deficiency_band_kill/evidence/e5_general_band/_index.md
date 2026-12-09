---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e5_general_band
desc: |
  The band ceiling generalized: for any strictly concave increasing
  target phi with phi' -> 0 and phi -> infinity, the gap-one greedy
  band's depth and parity words have factor complexity bounded by the
  order-cell count of phi's pairwise differences -- extending the
  route's kill to every polylogarithmic band (all c, kappa) and to
  power bands with theta < (sqrt(13)-3)/2, all corner words. The
  threshold is the ceiling's artifact, not the phenomenon's.
tags: []
sources: []
created: 2026-07-31T03:35:00Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e5_general_band

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e5_general_band/general_band_ceiling|general_band_ceiling]]: Candidate proof, tier 0: for any strictly concave increasing
target phi with phi' -> 0 and phi -> infinity, the gap-one greedy
band's depth and parity words have factor complexity bounded by
the order-cell count of phi's pairwise differences — extending the
cubic ceiling to every polylogarithmic band and to power bands
with theta < (sqrt(13)-3)/2.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e5_general_band/general_band_probe.py|general_band_probe.py]]: ...

***

Contents: `general_band_ceiling.md` (the generalized ceiling theorem —
candidate proof — with its instance table, the widened route
consequence, and the calibration's scope-honesty record),
`general_band_probe.py` (exit-determining calibration: three targets at
20,000 blocks, `Decimal` at 60 digits with minimum decision margins
printed, ceiling normal form verified, anti-greedy mutation control;
exit 0 = green), and `assets/general_band_calibration.json` (retained
finite calibration values and scope bounds).
Scope: the `kappa = 2` contradiction is asymptotic only (crossover
`N ≈ 3–5·10^3`); `theta = 1/2` sits outside the proved criterion and
is not claimed. `general_band_probe.py` is enrolled as `# evidence: entry`;
run it from the repository root with
`uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e5_general_band/general_band_probe.py`.
