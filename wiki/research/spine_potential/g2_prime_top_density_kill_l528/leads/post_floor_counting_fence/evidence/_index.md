---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/evidence
desc: |
  The witness family at three horizons (60/120/240 periods of the
  (1,1)+m*(2,1) schedule) with the m = 2 negative control: tame-ratio
  growth per period, shallow-pd density > 0.3, per-width tame-set
  closure inside the largest horizon, and the flat dyadic-visit
  maximum across a quadrupling horizon; plus the cocycle-collapse leg
  (the depth-1 mantissa cocycle, its twin sign reversal, the exact
  telescoping identity, the 1/(2P) floor, two negative controls).
  Exact integers throughout; stdlib only.
tags: []
sources: []
created: 2026-07-30T11:30:00Z
updated: 2026-12-09T06:13:26Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/evidence/cocycle_collapse.py|cocycle_collapse.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/evidence/main.py|main.py]]: ...

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/evidence/word_fence.py|word_fence.py]]: ...

***

word_fence.py builds the schedule family and measures its post-FLOOR
laws; cocycle_collapse.py proves the cocycle subsumption on cylinder
realizers; main.py gates the fence legs at the three horizons plus
the negative control. Committed outputs carry zero evidentiary
weight; re-run `uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_counting_fence/evidence/main.py` and `python3 cocycle_collapse.py`
and require exit 0 on both.
