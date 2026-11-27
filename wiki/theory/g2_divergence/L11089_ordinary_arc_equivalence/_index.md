---
name: theory/g2_divergence/L11089_ordinary_arc_equivalence
title: "Ordinary binary paths and rational-power arcs"
desc: "Ordinary binary paths and rational-power arcs. Exact scope and author standing."
tags: []
sources: []
id: L11089
statement: |
  For coprime integers a>b>=2, an infinite positive ordinary binary
  path b*y_(n+1)=a*y_n+(a-b)*e_n exists if and only if some eta>0
  satisfies ||eta*(a/b)^n||<1/a for every n>=0, where ||.||
  is distance to the nearest integer. In that case
  y_n=floor(b*eta*(a/b)^n), eta=xi/b, and the allowed digit is
  uniquely determined by y_n modulo b. The set of such eta is
  at most countable. For (a,b,M)=(2187,2048,1), the equivalent
  arc additionally requires floor(2048*eta)=0 modulo 139 after
  scaling z=139y; all source charges and prices scale by 139.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T11:00:56Z
---

# Ordinary binary paths and rational-power arcs

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11089_ordinary_arc_equivalence/_proof|_proof]]: Complete argument, controls and exact limitations.

***

**Standing.** Complete author argument, tier 0. No independent review or
Lean warrant is claimed. This result does not settle L528 or any whole
literal language.

Read the [complete argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/evidence/_index|shared evidence reconstructs the exact finite witnesses and source prices]].
The written argument, rather than finite enumeration, carries the universal
and limiting deductions.

**Research role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/power_banks/common_slope/positive_approximants/polynomial_selection/balanced_auxiliaries/weighted_content/selected_source_price/_index|selected-source sketch retains the missing nonzero quotient price and unrestricted-H2 bridge]].

## Roadmap

The stated result is closed at author standing. The general ordinary-source
supplier remains open.
