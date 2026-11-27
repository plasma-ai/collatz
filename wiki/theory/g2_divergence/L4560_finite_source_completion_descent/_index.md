---
name: theory/g2_divergence/L4560_finite_source_completion_descent
title: "Finite-source extraction under a strict completion budget"
desc: "Finite-source extraction under a strict completion budget."
tags: []
sources: []
id: L4560
statement: |
  For a positive shortcut 3x+1 source n, put x_t=T^t(n),
  P_n(t)=3^O_n(t)/2^t, K_n(t)=(x_t+1)/P_n(t), and
  D(y)=max_(s>=0)(3*v2(T^s(y)+1)-2*s).
  Assume n diverges and K_n(t) increases to a finite kappa(n).
  Fix 0<theta<1 and finite W. Suppose positive integer endpoints
  y_j tend to infinity and literal inverse words v_j take positive
  integer sources m_j to y_j, with D(y_j)<=W and
  (y_j+1)/P(v_j)<=theta*K_n(t_j) at some input times t_j.
  Then one fixed positive integer m has a divergent H2 orbit and
  kappa(m)<=theta*kappa(n). No fixed output source, output clock
  or smaller-source assumption is required in the supplier.
  Under L683, the divergent H2 class, if nonempty, has a global
  kappa-minimum, and the stated certificate family is impossible
  at such a minimum. L4557 windows with nonpositive initial
  gap and a*P_n(t)/P_m(r)<=theta supply the endpoint conditions
  when their uniform ratio and complete future guards are paid.
  At fixed cuts, these two initial inequalities restrict the reset
  slope exactly to [(y+1)/(x+1),theta*P_m(r)/P_n(t)].
  D(y) is determined by a finite actual prefix through
  H=13*bit_length(y+1). No cofinal certificate supplier is asserted.
status: proved
tier: 0
depends_on: ["L683", "L4506", "L4557", "L4558"]
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:06:59Z
---

# Finite-source extraction under a strict completion budget

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4560_finite_source_completion_descent/_proof|_proof]]: Complete extraction proof and the finite certificate tools.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
examination, grade or Lean warrant is asserted. The [proof](_proof.md)
retains every hypothesis and limitation; no proof of L528 is claimed.

**Dependency roles.** [[theory/spine_potential/L683_garcia_tal_floor/_index|L683 supplies finite completion on divergent ordinary sources]],
at its retained tier 0 with kernel and ungraded fidelity qualifications;
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 converts cofinal bounded full envelopes to H2]];
[[theory/g2_divergence/L4557_separated_pole_gap_transport/_index|L4557 supplies a sufficient complete-window certificate]];
[[theory/g2_divergence/L4558_exact_reset_gap_optimization/_index|L4558 supplies the finite reset arrangement]].

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/_index|The completion-budget sketch]]
places this result in the whole-target argument and identifies the remaining
one-integer supplier.

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/excursion_transport/companions/completion_budget/evidence/_index|the exact finite evidence scope]].
The finite tests use integer and rational arithmetic and retain their input
words. They do not establish a cofinal supplier.

## Roadmap

The displayed statement is complete at author standing. Cofinal endpoint
availability on one divergent positive H2 source remains open.
