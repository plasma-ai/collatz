---
name: theory/models_computation/moving_height_blocks/L9747_block_residue_duality
desc: |
  L9747: The original source and endpoint of a native block or cumulative boundary are its two least positive affine-carry residues.
tags: []
sources: []
id: L9747
statement: |
  For a nonempty actual block of the native maps (3,1),(3,-1),(5,1),
   write 2^A*z=d^T*x+C. Then 0<x<2^A, 0<z<d^T, and x is the least
   positive residue of -C*d^(-T) modulo 2^A while z is the least positive
   residue of C*2^(-A) modulo d^T. The same holds cumulatively at every
   boundary after the first, retaining the last nonempty cumulative word
   after absorption at 1.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:39:41Z
---

# theory/models_computation/moving_height_blocks/L9747_block_residue_duality

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9747_block_residue_duality/_proof|_proof]]: The original source and endpoint of a native block or cumulative boundary are its two least positive affine-carry residues.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent or formal verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the integer companion cap and exact affine identity]].

Equality of consecutive residues encodes native boundary matching. It does not imply an algorithmic lower bound or a uniform exit estimate.

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point rebuilds the exact finite inputs and checks]].

## Roadmap

The stated scope is retained at tier 0. The [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|uniform sixteen-boundary claim remains open]].
