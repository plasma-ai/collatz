---
name: spine_potential/L527_g1_tower_kill/leads/naive_approximant_boundary/evidence
desc: |
  Exact check of the naive-approximant boundary: closed form equals the
  direct series 2-adically, denominators exactly 3^{D_{i-1}} in lowest
  terms, error valuation exactly D_i + i - 1, and the deficit crossover
  by integer power comparisons; stdlib only, exit 0 = green.
tags: []
sources: []
created: 2026-08-01T07:23:26Z
updated: 2026-08-01T07:23:26Z
---

# spine_potential/L527_g1_tower_kill/leads/naive_approximant_boundary/evidence

[[spine_potential/L527_g1_tower_kill/leads/naive_approximant_boundary/_index|..]]

[[spine_potential/L527_g1_tower_kill/leads/naive_approximant_boundary/evidence/naive_boundary_check.py|naive_boundary_check.py]]: Closed form vs direct series (>= 900-bit 2-adic agreement), lowest-terms
denominators, the exact error-valuation law, and the crossover sign
pattern. Run: `python3 naive_boundary_check.py`; expect ALL PASS.

***
