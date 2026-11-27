---
name: theory/g2_divergence/L4537_selectable_monotone_reset_equivalence
title: "Monotone reset certificates with selectable bounds"
desc: "Finite completions characterize selectable-bound certificates by bounded output runs and a strict original normalized completion inequality."
tags: []
sources: []
id: L4537
statement: |
  Let x_t=T^t(n) be an ordinary positive divergent shortcut Collatz
  orbit with finite K_x=lim (x_t+1)/P_x(t), where P_x(t)=3^A_x(t)/2^t
  and A_x(t) counts odd steps before t.
  Fix an ordinary positive orbit y_s=T^s(m), and assume its analogous
  completion K_y is finite if y diverges. There exist epsilon>0,
  M>=epsilon, Cmax<infinity, increasing integer anchors t_0=s_0=0,
  eventually bounded positive output increments, and nondecreasing
  0<C_j<=Cmax with
  -M<=y_(s_j)+1-C_j P_y(s_j)(x_(t_j)+1)/P_x(t_j)<=-epsilon
  if and only if y diverges with eventually bounded odd runs and
  K_y/(m+1)>K_x/(n+1). Constants, anchors and the finite first output
  increment are selectable; prescribed bounds are not characterized.
status: proved
tier: 0
depends_on: [L4534]
created: 2026-10-27T18:15:00Z
updated: 2026-10-27T18:18:06Z
---

# Monotone reset certificates with selectable bounds

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4537_selectable_monotone_reset_equivalence/_proof|_proof]]: Finite completions characterize selectable-bound certificates by bounded output runs and a strict original normalized completion inequality.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review or whole-target proof is asserted.

This characterizes certificates for an already fixed output orbit. It constructs no paid divergent output and does not settle fixed-parameter feasibility.

**Dependency role.** [[theory/g2_divergence/L4534_monotone_normalized_slope_transport/_index|L4534 supplies the negative-strip consumer and certificate interface]].

## How to verify

Read the [argument](_proof.md), then run the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/evidence/_index|exact replay]]. Finite tests check
identities and witnesses; the quantified conclusion rests on the argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/supplier_boundaries/_index|supplier analysis]] retains the original-source
and whole-future obligations that remain open.
