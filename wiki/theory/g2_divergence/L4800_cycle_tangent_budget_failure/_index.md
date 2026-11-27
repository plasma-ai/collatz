---
name: theory/g2_divergence/L4800_cycle_tangent_budget_failure
title: "A first-order logarithmic window budget diverges on a fixed cycle"
desc: "The omitted nonlinear curvature has a positive cost at every period window, even though the logarithmic masses stay bounded."
tags: []
sources: []
id: L4800
statement: |
  Let x_t be the shortcut 3x+1 orbit of 1 and F_N(s,u)=sum_(t<N) s^t u^(x_t).
  For m>=1 put A_m=F_(2m), G_m=F_(2m+2)-F_(2m),
  rho_m=(|G_m|^2+2 Re(A_m conjugate(G_m)))/(1+|A_m|^2),
  T_m=integral rho_m and Y_m=integral (rho_m-log(1+rho_m)).
  Then Y_m>=1/71442, sum_(m=1)^J T_m>=J/71442-M_2 tends to infinity,
  and M_N=integral log(1+|F_N|^2)<=log 6 for every N>=1.
  The cuts 2m are consecutive full pd cuts of depth one.
  Thus a source-dependent bounded first-order budget on all actual H2 sources is false.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:03:00Z
updated: 2026-10-27T09:26:53Z
---

# A first-order logarithmic window budget diverges on a fixed cycle

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4800_cycle_tangent_budget_failure/_proof|_proof]]: The omitted nonlinear curvature has a positive cost at every period window, even though the logarithmic masses stay bounded.

***

**Standing.** Author-recorded proof, tier 0; no independent examination
or formal verification is claimed. This is a scoped result for the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/_index|same-source mixed logarithmic construction]],
not a proof or refutation of its uniform estimate or of L528.

The [proof](_proof.md) gives the exact hypotheses and all deductions.
The [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/evidence/_index|local evidence]] records the finite
arithmetic controls and any required interval calculation separately
from the infinite reasoning.

## Roadmap

The stated proposition is complete at author standing. Its application
to the uniform mass supplier remains open on the linked research page.
