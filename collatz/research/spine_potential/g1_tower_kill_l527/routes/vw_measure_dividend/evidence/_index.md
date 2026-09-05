---
name: research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/evidence
desc: |
  Exact-rational enclosure of the printed Vaananen-Wallisser exponent
  at the two theta-family instantiations and the deficit-ceiling
  conversion arithmetic; no floating point in the verdict path.
tags: []
sources: []
created: 2026-07-31T08:35:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/vw_measure_dividend/_index|..]]

***

- [util/vw_theta_enclosure.py](util/vw_theta_enclosure.py) —
  self-contained (python3, Fraction arithmetic, no third-party
  imports): encloses θ(1,0,γ₁) ∈ (47.9253, 47.9254) at
  γ₁ = 1 − log2/log3 and θ(2,0,γ₂) ∈ (4.7143, 4.7144) at
  γ₂ = 1 − (3/2)·log2/log3 using continued-fraction convergent bounds
  for log2/log3 and periodic-CF bounds for √5 and √17; re-verifies
  γ < Γ via the integer certificates 2^8 > 3^5 and 16·5 < 9^2; and
  checks the ceiling conversions 1 − 1/(1+θ) ∈ (0.82, 0.83) at the
  corridor value and ≈ 0.9796 at the constant-gap value. Prints
  CHECKS/FAILURES counts; exit output is all-green on re-run.
