---
name: theory/models_computation/tao_power_rate/L15069_first_entry_in_a_varying_set/_proof
desc: |
  Translate each mass array by an integer pair. Group
  by final site or discard. Repeat for the spread out
  densities before periodizing.
tags: []
sources: []
created: 2026-12-25T00:57:48Z
updated: 2026-12-25T00:57:48Z
---

# theory/models_computation/tao_power_rate/L15069_first_entry_in_a_varying_set/_proof

***

For [[theory/models_computation/tao_power_rate/L15069_first_entry_in_a_varying_set/_index|L15069]]
## Translation before reduction

First entry into $A$ must be at or after first entry into
the full interval. At $Y=y$ translate the pair by $(d_y,e_y)$,
assign the new label $s_y$ or discard the site if missing.
This contracts the sum of absolute errors over the clock
pairs and labels. On the scaled plane the same translations
are by $D_v(d_y,e_y)$, so the local formula follows.

The uniform cells of the proof of L15067 translate exactly
to other cells. The summed $L^1$ approximation therefore
holds also for the new spread out densities, with errors
bounded by the original errors. Periodize as in L15068.
Since each original density is a translate of
$\varphi_c\otimes q$, the discrepancy of the sum for
one label is at most $p_s^A D_L(\varphi_c\otimes q)$.
Summing proves the inequality. For the last assertion
divide the sum by $2p_A$ and apply L15068.
