---
name: spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence
desc: |
  The witness family at three horizons (60/120/240 periods of the
  (1,1)+m*(2,1) schedule) with the m = 2 negative control: tame-ratio
  growth per period, shallow-pd density > 0.3, per-width tame-set
  closure strictly inside the largest horizon (widths 0-8), and the
  flat dyadic-visit maximum across a quadrupling horizon. Exact
  integers throughout; standard library only.
tags: []
sources: []
created: 2026-07-30T11:30:00Z
updated: 2026-07-30T11:49:09Z
---

# spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/_index|..]]

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence/main.py|main.py]]: runs the driver at the three horizons plus the negative control and
requires every clause; exit 0 = green.

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence/out/_index|out/]]: Run artifacts of the fence driver (JSON per horizon); regenerated
by main.py, no evidentiary weight — the printed run is the record.

[[spine_potential/L528_g2_prime_top_density_kill/leads/post_floor_counting_fence/evidence/word_fence.py|word_fence.py]]: the driver: builds the schedule family (m in {2, 3, 5}), computes
tame ratios, shallow-pd times, per-width last tame times, and
dyadic-block visit counts, exact integers.

***
