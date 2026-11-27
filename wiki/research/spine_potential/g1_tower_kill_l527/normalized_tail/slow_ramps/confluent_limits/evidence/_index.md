---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/confluent_limits/evidence
desc: |
  Exact defect determinants and a rational certificate that the stated
  centered cubic lower estimate remains negative at four phases.
tags: []
sources: []
created: 2026-10-27T16:45:00Z
updated: 2026-10-27T16:48:19Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/confluent_limits/evidence

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/confluent_limits/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/confluent_limits/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/slow_ramps/confluent_limits/evidence/main.py

The first part reconstructs the h=3,n=6 polynomial at q=-1 for
all seven bank evaluations, with and without one internal depth
defect. The second part bounds pi by the alternating Machin formula,
log2(3) by integer powers, and C_4 by a partial sum and an integral
tail bound. Concavity gives a uniform upper bound for the specific
lower expression F_4 over [-1,1].

All comparisons are exact and require no stored output. The check
does not certify all centered valuation formulas or supply an upper
bound on actual polynomial content or primitive margins.
