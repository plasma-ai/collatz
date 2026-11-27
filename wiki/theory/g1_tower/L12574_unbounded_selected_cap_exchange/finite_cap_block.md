---
name: theory/g1_tower/L12574_unbounded_selected_cap_exchange/finite_cap_block
title: Complete C28 cap-block prices
desc: |
  Exact full-module source ideals and two-sided selected-price brackets through six cap exchanges.
tags: []
sources: []
created: 2026-10-30T03:48:27Z
updated: 2026-10-30T03:48:27Z
---

# Complete C28 cap-block prices

***

At C=28, N=110, consider all seven complete integral lattices with caps

    (55+o,54,54-o),  o=6,5,...,0.

Let mu_o be the unrestricted selected minimum in that lattice, with the same
original source C. The source integer is cleared by 3^(55+o), separately at
each stage. [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]] obtains a saturated integer basis from every
full contact matrix, checks the contact of every basis vector, computes the
whole source-image gcd, and exhibits an escaping integral representative. The
image floor divided by C^2 and the exact representative norm give the following
rigorous brackets; only their logarithms in this table are rounded.

| o | v2(g_o) | odd part of g_o | log2 lower bound for mu_o | log2 upper bound for mu_o |
| --- | --- | --- | --- | --- |
| 6 | 144 | 1 | 37.702577612 | 38.291306434 |
| 5 | 144 | 1 | 39.287540113 | 39.850335817 |
| 4 | 144 | 1 | 40.872502613 | 41.412167799 |
| 3 | 144 | 1 | 42.457465114 | 42.976663495 |
| 2 | 141 | 1 | 41.042427615 | 41.542279351 |
| 1 | 141 | 1 | 42.627390116 | 43.108921165 |
| 0 | 141 | 1 | 44.212352616 | 44.676978772 |

For example, mu_5/mu_6 > 4/3. This uses a lower bound
for the numerator and an upper bound for the denominator, not a ratio of two
LLL outputs. For the entire six-exchange block,

    60.5916 < mu_0/mu_6 < 125.7489.                 (P1)

In particular a factor (4/3) per exchange is false on this complete module.
The stage o=3 -> 2 actually replenishes the selected class: the rational
source-image ideal shrinks by 3/8, and the price brackets imply
mu_2/mu_3 < 0.531. This is a genuine saving after all previous directions and
new source values are admitted. Treating the high costs as a proof that full
replenishment is impossible would ignore this saving and is unwarranted.

All exact witnesses, rational prices and complete source-image checks are retained in [[research/spine_potential/g1_tower_kill_l527/selected_quadratic_characters/integral_blocks/evidence/_index|the complete integral-block evidence]]. Ratios of two upper bounds are not used as bounds on selected minima.
