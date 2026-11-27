---
name: theory/g2_divergence/L4761_finite_register_obstruction
title: "Obstruction to potentials using finitely many valuation centres"
desc: "An arbitrary nonlinear function of fixed finitely many rational 3-adic centres cannot lower the logarithmic coefficient of a unit inverse-time potential."
tags: []
sources: []
id: L4761
statement: |
  Let D={z in Z:z>=4 and v_2(z) in {2,3}}, f_d(z)=(3^d*z+2^d)/2^(d+1),
  and let g be the integral inverse of depth 3 when available, then depth 2.
  Fix finitely many rational centres c_i, nonzero rational a_i, a real alpha,
  any real-valued function Phi on attainable vectors J(z)=(v_3(a_i*(z-c_i)))_i,
  and a bounded real function h. Exclude the finitely many zero forms.
  If W(z)=alpha*log_2(z)+Phi(J(z))+h(z) satisfies W(z)-W(g(z))>=d+1
  on every literal greedy inverse edge of depth d with both endpoints in D,
  outside a fixed finite exceptional set, then alpha>=3/log_2(9/8).
  If also W(z)<=c*log_2(z)+O(1) on D outside a finite set, then c>=alpha.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:42:12Z
---

# Obstruction to potentials using finitely many valuation centres

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4761_finite_register_obstruction/_proof|_proof]]: An arbitrary nonlinear function of fixed finitely many rational 3-adic centres cannot lower the logarithmic coefficient of a unit inverse-time potential.

***

**Standing.** Author-recorded proof, tier 0; no independent review
or solution of L528 is asserted.

The [proof](_proof.md) gives the full argument and its scope.

## Roadmap

This statement is proved at its displayed scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/_index|root-potential sketch]] keeps the arbitrary-switch height
bound and unrestricted H2 extraction open. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/evidence/_index|exact evidence]] checks the stated finite
instances and controls; it is not a substitute for the universal proof.
