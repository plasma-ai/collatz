---
name: theory/g2_divergence/L4763_subcritical_envelope_excess
title: "Unbounded subcritical excess of the moving-centre envelope"
desc: "A literal ordinary two-run family defeats every constant-error bound at the critical ternary height when the time penalty is subcritical."
tags: []
sources: []
id: L4763
statement: |
  Let H_tau be the envelope of L4762. For every real tau with
  0<=tau<log_3(2), the quantity H_tau(z)-log_3(z) is unbounded above on
  ordinary integers z>=4 with v_2(z) in {2,3}. Thus no fixed constant C
  gives H_tau(z)<=log_3(z)+C on all sufficiently large such integers.
status: proved
tier: 0
depends_on: ["L4762"]
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:42:12Z
---

# Unbounded subcritical excess of the moving-centre envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4763_subcritical_envelope_excess/_proof|_proof]]: A literal ordinary two-run family defeats every constant-error bound at the critical ternary height when the time penalty is subcritical.

***

**Standing.** Author-recorded proof, tier 0; no independent review
or solution of L528 is asserted.

The [proof](_proof.md) gives the full argument and its scope.

**Dependency role.** [[theory/g2_divergence/L4762_moving_centre_envelope/_index|L4762 supplies the envelope recurrence and attained-word identities]].

## Roadmap

This statement is proved at its displayed scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/_index|root-potential sketch]] keeps the arbitrary-switch height
bound and unrestricted H2 extraction open. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/power_separation/joint_residue_transfer/root_potentials/evidence/_index|exact evidence]] checks the stated finite
instances and controls; it is not a substitute for the universal proof.
