---
name: theory/g2_divergence/L10288_collisions_with_divergent_log_mass
title: "A fixed shallow tape with collisions and divergent logarithmic mass"
desc: "One fixed integer tape satisfies the shallow and height controls, has divergent logarithmic mass, and has more than quadratic-logarithmic collisions on unbounded cuts, but fails exact forcing."
tags: []
sources: []
id: L10288
statement: |
  There is one explicitly defined strictly increasing sequence of positive
  integers x_t, starting at401, such that v2(x_t+1)=1 for every t,
  2(x_(t+1)+1)<=3(x_t+1), and x_(t+h)-x_t tends to infinity for
  every fixed h>=1. Thus every time is full pd of depth1.
  For F_N=sum_(t<N)s^t u^(x_t) and M_N=integral_(T^2)log(1+|F_N|^2),
  M_N tends to infinity, relative to L4404's retained author standing.
  If Cpair_N counts unordered pairs i<j of starts with equal spatial
  displacement x_(i+h)-x_i=x_(j+h)-x_j for a common positive lag h
  and i+h,j+h<N, there are unbounded cuts N_j=R_j+2L_j with
  Cpair_(N_j)>=binom(L_j,3), Cpair_(N_j)/(N_j^2 log N_j) tending
  to infinity, and M_(N_j)>=(1/16)log(1+L_j/8).
  The construction writes x_t=4z_t+1 and starts with a_0=100,R_0=0.
  At stage j>=0, d_j=j+1 and
  L_j=max(16384,64R_j^2,(j+2)^2).
  Append z=a_j+d_j r for0<=r<L_j, then
  z=b_j+d_j h+h^2 for0<=h<L_j, where b_j=a_j+d_j L_j.
  Set R_(j+1)=R_j+2L_j and a_(j+1)=z_last+d_(j+1).
  The tape is not a shortcut orbit: its first transition401->405
  differs from T(401)=602. It refutes the generic analytic inference
  that divergent logarithmic mass forces collision counts below
  order N^2 log N on every unbounded cut set; it refutes no such
  assertion restricted to actual divergent Collatz orbits.
status: proved
tier: 0
depends_on: [L4404]
created: 2026-10-28T09:20:54Z
updated: 2026-12-09T08:08:24Z
---

# A fixed shallow tape with collisions and divergent logarithmic mass

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10288_collisions_with_divergent_log_mass/_proof|_proof]]: An explicit alternating linear and quadratic block construction, exact moments, a direct mass lower bound and the fixed-lag rationality obstruction.

***

**Standing.** Author-recorded proof, tier 0, conditional on the retained
author rationality criterion. No independent review or formal verification
is asserted. This is a non-orbit counterexample to an analytic inference,
not to L528 or to an original-source arithmetic theorem.

**Dependency role.**
[[theory/g2_divergence/L4404_integer_hardy_quotient_rationality/_index|L4404 converts a bounded-mass subsequence into rationality after the parameter outer-factor construction]].
The proof supplies that construction and separately uses the tape's
fixed-lag separation to exclude a rational recurrence.

## How to verify

Read [_proof.md](_proof.md), which constructs the entire sequence and
proves its all-stage properties. From the repository root run:

    uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/evidence/main.py

The finite block moment checks recompute L=4,8,16,32,64.
They are consistency checks for the exact formulas, not a substitute for
the infinite construction or the rationality argument.

## Scope

[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/anchored_source|The research sketch distinguishes this failed inference from the missing original-source supplier]].
Large unweighted collision counts alone do not settle the logarithmic
mass, and the necessary collision price has no converse supplied here.

## Roadmap

The stated non-orbit high-collision counterexample is closed at author standing (tier 0; no independent review or Lean formalization). Supplying an original-source arithmetic bound on logarithmic mass beyond unweighted collision counts in [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/anchored_source|the anchored-source sketch]] remains open.
