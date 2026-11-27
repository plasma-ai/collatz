---
name: theory/g2_divergence/L8791_paired_odd_residue_rigidity
title: "Odd residue state does not contract the paired language"
desc: "Odd residue state does not contract the paired language."
tags: []
sources: []
id: L8791
statement: |
  Let M be any positive odd integer. There is no contracting affine rule
  y=alpha*x+beta_(u,e), 0<alpha<1, with u=x mod M and e in {0,1}, which
  is integral on every whole cylinder for the current seven-bit motif
  M0=1101110 or M1=1110110 and maps every legal source transition to another
  M0/M1 block at the same clock. The same exclusion holds when the offset
  depends on any fixed finite future input window and an odd residue state.
status: proved
tier: 0
depends_on: ["L4507"]
created: 2026-10-28T17:30:00Z
updated: 2026-10-28T17:42:41Z
---

# Odd residue state does not contract the paired language

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8791_paired_odd_residue_rigidity/_proof|_proof]]: Argument, hypotheses and limits at author standing.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review or formal verification is claimed. This is a scoped intermediate
result; L528 and GE_bin remain open.

**Dependency role.** [[theory/g2_divergence/L4507_paired_local_selfmap_rigidity/_index|L4507 excludes the finite-window rule after the odd residue state is removed]]. The current-block case has the direct argument below.

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/evidence/_index|shared exact
evidence]] reconstructs the finite controls and calibrations. Its finite
success is not a substitute for the infinite argument.

## Roadmap

There is no remaining gap in this scoped statement at its recorded author
standing. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paid_bank_selection/_index|original-payment sketch]] keeps the unproved
whole-future supplier and the permitted repairs separate.
