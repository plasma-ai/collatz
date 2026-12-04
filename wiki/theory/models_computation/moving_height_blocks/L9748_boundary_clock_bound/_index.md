---
name: theory/models_computation/moving_height_blocks/L9748_boundary_clock_bound
desc: |
  L9748: A fixed number of moving-height block boundaries has a uniform logarithmic shortcut-time cost.
tags: []
sources: []
id: L9748
statement: |
  Let x>1 be odd, K=bitlength(x), and let A_j be the cumulative
   valuation cost through j>=1 actual moving-height 3x+1 blocks, holding
   the cumulative word fixed after absorption. Then
   A_j < (13/3)*(K+5/3)*((8/5)^j-1)+j/4.
   If B^j(x)<x, the ordinary shortcut stopping time is at most A_j.
   Thus each fixed D_J implies a uniform O_J(log x) shortcut stopping bound;
   no converse or bounded-ratio-ranking equivalence is asserted.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:39:41Z
---

# theory/models_computation/moving_height_blocks/L9748_boundary_clock_bound

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9748_boundary_clock_bound/_proof|_proof]]: A fixed number of moving-height block boundaries has a uniform logarithmic shortcut-time cost.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent or formal verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the endpoint cap and sharp relative carry allowance]].

This sufficient horizon is at least as strong as Collatz. No claim that its open step is a strictly weaker keystone is made.

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point rebuilds the exact finite inputs and checks]].

## Roadmap

The stated scope is retained at tier 0. The [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|uniform sixteen-boundary claim remains open]].
