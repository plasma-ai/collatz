---
name: theory/g2_divergence/L8793_paired_b_forward_minimum
title: "The complete forward minimum of the paired B construction"
desc: "The complete forward minimum of the paired B construction."
tags: []
sources: []
id: L8793
statement: |
  For any positive ordinary source with infinite paired code e0,e1,... in
  M0=1101110,M1=1110110, let B0=(17n-b_e0)/32 with b0=75,b1=55.
  The global forward minimum of B is B1=(17n-75)/64 if e0=0,
  B5=(459n-877)/1024 if e0=e1=1, and B8=(4131n-5333)/8192
  if e0=1,e1=0. In the latter two cases the minimum is 2 modulo 3,
  so its positive odd predecessor is respectively (153n-463)/512
  or (1377n-3143)/4096. These sources join B; no paired image closure
  is asserted.
status: proved
tier: 0
depends_on: ["L4500"]
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:42:41Z
---

# The complete forward minimum of the paired B construction

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8793_paired_b_forward_minimum/_proof|_proof]]: Argument, hypotheses and limits at author standing.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review or formal verification is claimed. This is a scoped intermediate
result; L528 and GE_bin remain open.

**Dependency role.** [[theory/g2_divergence/L4500_restricted_return_phase_descent/_index|L4500 supplies B's literal phase construction and block words]].

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/evidence/_index|shared exact
evidence]] reconstructs the finite controls and calibrations. Its finite
success is not a substitute for the infinite argument.

## Roadmap

There is no remaining gap in this scoped statement at its recorded author
standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/_index|original-payment sketch]] keeps the unproved
whole-future supplier and the permitted repairs separate.
