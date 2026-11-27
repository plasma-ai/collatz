---
name: theory/g1_tower/L3500_h1_linear_anchor_envelope
title: H1 excludes a linear anchor-value envelope
desc: |
  A depth-capacity count excludes linear growth of all odd-run start values, but supplies no reciprocal summability theorem.
tags: []
sources: []
id: L3500
statement: |
  For a positive shortcut 3x+1 orbit write y_t=x_t+1 and d_t=v2(y_t).
  Assume every future maximum max_(h>=0)(3d_(t+h)-2h) is finite and
  attained, and d_t tends to infinity along present-dominated times.
  Let t_j enumerate the starts of maximal odd runs. Then y_(t_j) is not
  O(j+1); equivalently limsup_j y_(t_j)/(j+1)=infinity.
  More generally, if indices are assigned to distinct positive integer
  values y<=H of exact depth d>=D, and each target covers at most
  floor(3d/2)+1 indices, their number is at most H(3D+5)2^(-D).
  Consequently a realized H1 word cannot have its run-start balances
  A_j=2^(S_j+E_j)/3^S_j bounded both above and away from zero.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T03:31:25Z
---

# H1 excludes a linear anchor-value envelope

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3500_h1_linear_anchor_envelope/_proof|_proof]]: A depth-capacity count excludes linear growth of all odd-run start values, but supplies no reciprocal summability theorem.

***

The [proof](_proof.md) is author-recorded at tier 0. No independent
review or Lean proof is claimed.

The [[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/_index|paid prefix construction]] states the
role and limits of this result in the L527 argument. Its
[[research/spine_potential/g1_tower_kill_l527/nonlinear_values/full_coefficient_norm/prefix_profiles/evidence/_index|portable evidence]] checks finite
instances and original-bank controls; the infinite statement rests on the proof.

## Roadmap

The stated proposition has no remaining proof gap at its recorded standing.
The separate supplier of inexpensive certificates on arbitrary H1 words remains open.
