---
name: research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e4_res_composition
desc: |
  The recovered-(RES)-sawtooth composition verdict: the schedule's
  rho profile grows like sqrt(N) (peak rho_r > T_r - 1 with
  N_r = O(T_r^2), targets T_{r+1} >= 5T_r/4), so it never satisfies
  the route's log-bounded profile hypothesis -- the composition is
  dead by a profile-mismatch theorem, irrespective of the schedule's
  factor complexity; finite complexity data retained as data only.
tags: []
sources: []
created: 2026-07-31T03:35:00Z
updated: 2026-12-09T06:58:27Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e4_res_composition

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e4_res_composition/FORMULATION|FORMULATION]]: Formulation of the composition leg: the recovered (RES) sawtooth is
regenerated independently with exact thresholds to 200,000 symbols
and must equal the tracked copy of the computed word, a suffix automaton
measures its exact factor complexity at three horizons, and a
symbol-flip mutation must change the route-facing vector; the
log-bounded-rho hypothesis itself is tested by composition_proof.md,
whose failure is exit-determining for the composition.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e4_res_composition/composition_proof|composition_proof]]: Candidate proof, awaiting adversarial audit: the recovered (RES)
sawtooth generator's rho profile grows on the order of sqrt(N), so
it never satisfies Lane A's log-bounded-rho hypothesis — the
proposed composition with the band kill is dead by profile
mismatch, independently of the schedule's measured factor
complexity.

[[research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e4_res_composition/lane_a_probe.py|lane_a_probe.py]]: ...

***

Contents: `composition_proof.md` (the profile-mismatch theorem — the
walling brick: `rho_r / log2(E_r + 2) -> infinity` at the peaks, so no
`c, K` give the eventual `rho_j <= c log2(j+2) + K` the route's
implication requires), `FORMULATION.md` (pins and falsification
conditions, fixed before execution), `lane_a_probe.py` (independent
exact regeneration of the schedule — the computed word checked byte for
byte against the tracked `assets/schedule.bin` (SHA-256 prefix 72335028),
the same word as the e2 materialization — plus exact suffix-automaton
factor counts at three
horizons and an interior bit-flip mutation control; exit 0 = green),
`output/results.json`.
The finite complexity table (`p(8..32) = 26/101/190/308`, saturated
across horizons) is data only and proves no asymptotic ceiling; the
composition dies one hypothesis earlier, on the profile.
`lane_a_probe.py` is enrolled as `# evidence: entry`; run it from the
repository root with
`uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/routes/complexity_deficiency_band_kill/evidence/e4_res_composition/lane_a_probe.py`.
