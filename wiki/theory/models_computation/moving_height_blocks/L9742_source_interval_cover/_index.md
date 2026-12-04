---
name: theory/models_computation/moving_height_blocks/L9742_source_interval_cover
desc: |
  L9742: Exact fixed-endpoint source intervals, native height guards and a deterministic sublinear candidate bound at each source height.
tags: []
sources: []
id: L9742
statement: |
  For the actual moving-height map of (d,c) in {(3,1),(3,-1),(5,1)}, let
   odd x>1 have height h and first J>=1 boundary endpoints all at least x.
   Write the local edge counts t_i, total T, total valuation A, and final
   endpoint z. Set eta_d(h,t)=min((d+2)/(3d^2),1/(d*2^h)+4/(d*(d-2)*2^t))
   and b_+=product_i(1+eta_d(h,t_i)), b_-=product_i(1-eta_d(h,t_i)).
   For c=1, 2^A*z/(d^T*b_+)<=x<2^A*z/d^T; for c=-1,
   2^A*z/d^T<x<=2^A*z/(d^T*b_-). The count and height guards in the proof
   give finite exact candidate covers at each fixed z,J and source cutoff.
   For d=3,c=1 and fixed J, at source height h the cover has
   O_J(h*(1+2^((1-1/log2(3))*h))) candidate entries. Candidates must still
   satisfy the full native blocks; no interval is asserted to be a legal transition.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:39:41Z
---

# theory/models_computation/moving_height_blocks/L9742_source_interval_cover

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9742_source_interval_cover/_proof|_proof]]: Exact fixed-endpoint source intervals, native height guards and a deterministic sublinear candidate bound at each source height.

***

**Standing.** Author-recorded, tier 0. The complete argument is in [_proof.md](_proof.md). No independent or formal verification is asserted.

**Dependency roles.** [[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies native endpoint caps and the affine source/carry identity]].

The signed controls obey these necessary windows too. Only full native replay accepts a candidate. The deterministic exponent is about 0.3691 for a fixed endpoint, not for a search over every endpoint.

**Evidence.** The [[theory/models_computation/moving_height_blocks/evidence/_index|shared entry point rebuilds the exact finite inputs and checks]].

## Roadmap

The stated scope is retained at tier 0. The [[theory/models_computation/moving_height_blocks/L9738_sixteen_block_descent/_index|uniform sixteen-boundary claim remains open]].
