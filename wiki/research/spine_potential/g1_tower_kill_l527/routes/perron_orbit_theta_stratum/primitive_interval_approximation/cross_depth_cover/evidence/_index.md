---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/cross_depth_cover/evidence
desc: |
  Exact one-change clearing, full ambient lattice saturation, physical
  overlap, literal valuation and finite error controls. Explicit paid
  boundary pairs test both rounding cases. Cofinal rank is proved in
  the owning argument, not inferred from these finite computations.
tags: []
sources: []
created: 2026-10-21T00:00:00Z
updated: 2026-10-21T22:20:35Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/cross_depth_cover/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/cross_depth_cover/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/cross_depth_cover/evidence/main.py|main.py]]: ...

***

From the repository root, run `uv run --no-sync python` followed by
`wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/cross_depth_cover/evidence/main.py`.
Default and `--quick` have identical scope and take a few seconds.
The driver uses exact rational/integer arithmetic, the standard library,
python-flint with one thread, and the shared Checker. It reads no private
files, source downloads or other evidence implementation, and writes no
mathematical inputs. Its controls are specified in the source.

The checks compare direct affine iteration with the ordered normalized
coefficients, including signed rational terminal values and their fixed
initial denominator. They test odd clearing, the two depth-increment
roundings, the real finite-error bound, literal valuation, the full
ambient integer-kernel certificate, and the rational overlap after
rescaling to a common variable. A supplied formally independent pair
with collinear nonzero evaluations prevents interpreting formal rank as
evaluated separation. It is not a complete-core counterexample.

The driver also detects omission of the carry ratio or its denominator
and reconstructs the exact 3-adic coefficient valuations used by the
owning proof. The universal height estimates, cofinal formal-rank theorem
and its limited implication for a hypothetical rational seed are the
written argument. Finite passing controls do not supply the remaining
evaluated-line theorem. All checks have author standing only.
