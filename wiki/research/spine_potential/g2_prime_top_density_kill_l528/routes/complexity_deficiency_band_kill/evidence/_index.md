---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence
desc: |
  Exit-determining leg for the band kill's measurements: exact
  regime-entry crossing certificates, two-sided band membership at
  every block past entry (24,000 blocks), factor-complexity saturation
  at three horizons with pinned values p(8..32) = 9/26/56/91, the
  escape-demand comparison (700x margin below 2^16), and the
  complement split (de Bruijn member 4096 aligned six-cell factors and
  p(36) = 991 vs periodic p = 11); main.py exits 0 = green, every
  check mutation-audited.
tags: []
sources: []
created: 2026-07-30T13:21:05Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e2_res_schedule/_index|e2_res_schedule/]]: The recovered (RES) sawtooth schedule package: repaired
deterministic materialization at horizon 200,000 (W4 pre-step
repair only; schedule SHA-256 prefix 72335028, 23 cycles passing
W1-W6, repaired counts 82 <= 1620 at theta=4 and 196 <= 6480 at
theta=16) plus an independent audit that regenerates and
byte-compares the full word. Word-level countermodel only.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e3_band_ceiling/_index|e3_band_ceiling/]]: The closed owed leg: the cubic factor-complexity ceiling for the
logarithmic greedy band (candidate proof, all real c > 0 -- depth
and parity words O_c(N^3) via the exact ceiling normal form
s_{j+1} = ceil f(j)), with the exact driver verifying the normal
form on 23,926 brackets at c = 2, reproducing the pinned complexity
values, and firing a reverse-greedy mutation control.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e4_res_composition/_index|e4_res_composition/]]: The recovered-(RES)-sawtooth composition verdict: the schedule's
rho profile grows like sqrt(N) (peak rho_r > T_r - 1 with
N_r = O(T_r^2), targets T_{r+1} >= 5T_r/4), so it never satisfies
the route's log-bounded profile hypothesis -- the composition is
dead by a profile-mismatch theorem, irrespective of the schedule's
factor complexity; finite complexity data retained as data only.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e5_general_band/_index|e5_general_band/]]: The band ceiling generalized: for any strictly concave increasing
target phi with phi' -> 0 and phi -> infinity, the gap-one greedy
band's depth and parity words have factor complexity bounded by the
order-cell count of phi's pairwise differences -- extending the
route's kill to every polylogarithmic band (all c, kappa) and to
power bands with theta < (sqrt(13)-3)/2, all corner words. The
threshold is the ceiling's artifact, not the phenomenon's.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/main.py|main.py]]: ...

***

main.py gates the route's measured legs; the e2-e5 subdirectories
carry the recovered sawtooth schedule package, the cubic band
ceiling, the composition verdict, and the generalized band ceiling,
each with its own driver and controls. Committed outputs carry zero
evidentiary weight; re-run `uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/main.py` and the subdirectory
drivers and require exit 0.
