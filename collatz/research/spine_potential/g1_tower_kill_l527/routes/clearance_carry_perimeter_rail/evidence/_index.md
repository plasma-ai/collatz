---
name: research/spine_potential/g1_tower_kill_l527/routes/clearance_carry_perimeter_rail/evidence
desc: |
  Verification scripts for the exact-law kit and the route's computed
  ratios: per-hop laws A-D with mutation controls on 12,871 anchor
  hops, the spacing check closing the weld transfer, and the
  trailing-ones/floor-height ratios on the L614 deep ray.
tags: []
sources: []
created: 2026-07-31T08:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/g1_tower_kill_l527/routes/clearance_carry_perimeter_rail/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/clearance_carry_perimeter_rail/_index|..]]

***

Three self-contained scripts (python3, exact integer arithmetic, no
third-party imports), re-runnable from this directory:

- [util/cc_check.py](util/cc_check.py) — generates THEOREM U anchor
  chains from 9 seeds and verifies LAWS A–D per hop (12,871 hops) plus
  the spacing identity `r'−r = d+g > d` (12,880 checks); prints ALL
  GREEN and per-law counts.
- [util/cc_control.py](util/cc_control.py) — mutation controls: the
  one-extra-bit strengthening of LAW D fails on every applicable hop
  (7,221/7,221) — the composed congruence's defect is exactly the
  pending one; the one-extra-trit strengthening of LAW B fails except
  where 3 | m (no distributional claim — the sample is
  cycle-dominated).
- [util/cc_rho.py](util/cc_rho.py) — the trailing-ones fraction ρ and
  the floor/height ratio on the L614 saturation ray's
  truncated-endpoint stream (ρ → ≈ 0.32, floor/height → ≈ 0.29),
  against ρ = 1 on the constant-itinerary ghost — the route's
  ghost-pre-kill and fully-coupled-regime numbers.
