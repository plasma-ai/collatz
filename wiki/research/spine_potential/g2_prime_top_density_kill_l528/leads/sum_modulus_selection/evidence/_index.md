---
name: research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/evidence
desc: |
  Jump-level height battery: all 268 reference F_5/F_23 jump levels
  r* <= 40 with LLL bases certified exactly, spanning heights at most 8
  and witness heights at most 6, the end-defect and EF28 controls with
  lambda_(r+1) = g_0, interior controls, witness shapes, and EF28 with a
  declared Thue-Morse tail. Finite; decides nothing infinite.
tags: []
sources: []
created: 2026-10-20T01:44:39Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/evidence

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python
wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/evidence/main.py`
from the repository root (`--quick` stops at `r* <= 24`). Both modes take a
few seconds. python-flint proposes the reduced bases; membership, rank and
covolume are certified in exact integer arithmetic.

`assets/README.md` describes the files in `assets/`.
