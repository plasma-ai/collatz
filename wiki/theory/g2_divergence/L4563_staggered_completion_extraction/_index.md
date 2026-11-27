---
name: theory/g2_divergence/L4563_staggered_completion_extraction
title: "Staggered completion payment and later depth exits"
desc: "A uniform entrance budget extracts one divergent H2 source even when shallow exits occur arbitrarily later."
tags: []
sources: []
id: L4563
statement: |
  For the positive shortcut map T, put P_m(r)=3^O_m(r)/2^r,
  K_m(r)=(T^r(m)+1)/P_m(r), and
  D(y)=max_(s>=0)(3*v2(T^s(y)+1)-2*s).
  Fix finite B and W. Suppose ordinary positive integer sources m_j
  and nonnegative integer clocks r_j satisfy K_m_j(r_j)<=B and
  T^r_j(m_j)->infinity. Suppose every j has a finite s_j>=0 with
  D(T^(r_j+s_j)(m_j))<=W. Then one fixed positive integer m has
  a divergent H2 orbit and lim_r K_m(r)<=B. The hypothesis r_j->infinity
  may replace entrance growth. No bound on s_j, relative exit height,
  or completion cost at the exit is required. At a finite global
  completion minimum of the divergent H2 class, a family with B below
  that minimum is impossible. If B=theta*kappa(n), 0<theta<1,
  simultaneous exit certificates hold for any fixed theta<theta'<1
  at all sufficiently late input clocks. No occurrence supplier is asserted.
status: proved
tier: 0
depends_on: ["L4506", "L4560"]
created: 2026-10-27T01:30:50Z
updated: 2026-10-27T01:47:58Z
---

# Staggered completion payment and later depth exits

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4563_staggered_completion_extraction/_proof|_proof]]: Complete author-recorded argument with exact hypotheses and remaining scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
examination, grade or Lean warrant is asserted. The [complete proof](_proof.md)
establishes the displayed statement at this standing.

**Dependency roles.** [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 converts cofinal bounded full envelopes to H2]]. [[theory/g2_divergence/L4560_finite_source_completion_descent/_index|L4560 supplies the completion-minimum framework]], with its qualified use of L683. The extraction itself needs no external summability theorem.

**Role and limits.** Entrance payment and exit depth may be checked at different clocks. The theorem consumes their occurrence.

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/_index|The staggered-exit sketch]] places the result at its
exact link in the whole-target argument. It does not claim a solution of L528.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/staggered_exits/evidence/_index|the exact evidence scope]].
The evidence entry point checks finite instances and explicit inequalities;
the infinite conclusions use the written reductions.

## Roadmap

The displayed statement is complete at author standing. Cofinal ordinary
source availability and actual future shallow-depth exits remain open.
