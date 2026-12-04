---
name: theory/models_computation/moving_height_blocks/L9744_endpoint_lift_fibre_inheritance
desc: |
  L9744: Backward inheritance of an empty unpaid fibre under a native endpoint insertion is false at the same original-source cutoff.
tags: []
sources: []
id: L9744
statement: |
  Let B be the actual moving-height 3x+1 block map and let F_J(z;U)
   contain the odd originals 1<x<=U with B^J(x)=z and B^i(x)>=x for 1<=i<=J.
   For every J>=1 and
   odd z>1 not divisible by 3, if F_J(z;z) is empty, then
   F_J(4z+1;min(z,B(z))) is empty.
status: refuted
tier: 0
depends_on: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:39:41Z
---

# theory/models_computation/moving_height_blocks/L9744_endpoint_lift_fibre_inheritance

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9744_endpoint_lift_fibre_inheritance/_refutation|_refutation]]: Backward inheritance of an empty unpaid fibre under a native endpoint insertion is false at the same original-source cutoff.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_refutation.md](_refutation.md). No independent or formal verification is asserted.

[[theory/models_computation/moving_height_blocks/L9743_minimum_source_bellman/_index|L9743 gives the valid common-boundary repair and keeps the original cutoff]].

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point rebuilds the exact finite inputs and checks]].

## Roadmap

The stated scope is retained at tier 0. The [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|uniform sixteen-boundary claim remains open]].
