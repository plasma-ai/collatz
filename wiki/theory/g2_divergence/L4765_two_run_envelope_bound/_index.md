---
name: theory/g2_divergence/L4765_two_run_envelope_bound
title: "Relaxed envelope bound for a complete two-run family"
desc: "Every accepted string of depth-three blocks from 4(3^m-1), m positive odd, satisfies the proposed envelope bound with zero additive constant."
tags: []
sources: []
id: L4765
statement: |
  Let m be a positive odd integer, u=4*(3^m-1), and n>=0.
  Suppose the literal future word 3^n from u is accepted, including its
  terminal membership in D={z>=4:v_2(z) in {2,3}}, and put y=f_3^n(u).
  For the envelope of L4762, H_(3/5)(y)=m+3n/5 and
  H_(3/5)(y)<(7/10)*log_2(y). This includes n=0.
status: proved
tier: 0
depends_on: ["L4762"]
created: 2026-10-27T17:35:00Z
updated: 2026-10-27T17:42:12Z
---

# Relaxed envelope bound for a complete two-run family

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4765_two_run_envelope_bound/_proof|_proof]]: Every accepted string of depth-three blocks from 4(3^m-1), m positive odd, satisfies the proposed envelope bound with zero additive constant.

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
