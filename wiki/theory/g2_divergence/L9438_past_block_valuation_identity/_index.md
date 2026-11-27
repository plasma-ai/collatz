---
name: theory/g2_divergence/L9438_past_block_valuation_identity
title: "Exact odd-prime valuation of past block collisions"
desc: "For the 10/110 block class, an original endpoint difference has exactly one plus the common suffix odd depth as its odd-prime valuation."
tags: []
sources: []
id: L9438
statement: |
  Let (q,s) be (3,1),(3,-1) or (5,1), use z=(q-2)x+s,
  and G_d(z)=q^d z/2^(d+1)+s/2 for d in {1,2}.
  Compare two endpoints of one integer history whose backwards block
  codes have longest common suffix d_1,...,d_k. Suppose their first
  differing blocks have predecessors already after at least one block,
  so both predecessors are s/2 modulo q. Then
  v_q(z_j-z_i)=1+d_1+...+d_k. Initial-boundary cases are excluded.
  Different past codes in this class therefore give no automatic
  hidden q-adic precision beyond the common suffix.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:48:09Z
updated: 2026-10-28T03:48:09Z
---

# Exact odd-prime valuation of past block collisions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9438_past_block_valuation_identity/_proof|_proof]]: For the 10/110 block class, an original endpoint difference has exactly one plus the common suffix odd depth as its odd-prime valuation.

***

**Standing.** Author-recorded proof, tier 0. No independent examination,
keystone classification or proof of L528 is claimed.

Let (q,s) be (3,1),(3,-1) or (5,1), use z=(q-2)x+s,
and G_d(z)=q^d z/2^(d+1)+s/2 for d in {1,2}.
Compare two endpoints of one integer history whose backwards block
codes have longest common suffix d_1,...,d_k. Suppose their first
differing blocks have predecessors already after at least one block,
so both predecessors are s/2 modulo q. Then
v_q(z_j-z_i)=1+d_1+...+d_k. Initial-boundary cases are excluded.
Different past codes in this class therefore give no automatic
hidden q-adic precision beyond the common suffix.



The [proof](_proof.md) gives the complete argument at this scope.
The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/_index|finite evidence owner]] states
its exact inputs, command and limits. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/quantitative_banks/evidence/main.py`.
Finite checks do not replace the written all-order deductions.

## Roadmap

The identity is complete at author standing. Other return grammars and initial-boundary coincidences remain outside its scope.
