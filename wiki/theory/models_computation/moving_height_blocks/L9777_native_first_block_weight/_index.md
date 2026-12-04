---
name: theory/models_computation/moving_height_blocks/L9777_native_first_block_weight
desc: |
  L9777: native first-block counts and source-ratio weights have all-height exponential upper bounds.
tags: []
sources: []
id: L9777
statement: |
  Let B be the accelerated odd 3x+1 block ending when its valuation sum first
  exceeds the starting binary height, or at 1, with 1 absorbing. For integer
  h>=1 let E_1(h) be the odd x in [2^h,2^(h+1)) with B(x)>=x, N_1=|E_1|,
  and W_1=sum_{x in E_1} sqrt(B(x)/x), W_0=2^(h-1). Then
  W_1<2*lambda^h*W_0, where lambda=(1+sqrt(3))/(2sqrt(2))<29/30.
  Also N_1<=(2^theta-1)*2^((1-I)h), where L=log2(3),
  theta=log2(L/(L-1)), M=3^(theta-1)/(2^theta-1), and I=-log_3(M)>0.
  These are native upper bounds, not matching asymptotic rates or later-block conditional laws.
status: proved
tier: 0
depends_on: [L9733]
created: 2026-10-28T22:50:00Z
updated: 2026-10-28T23:10:58Z
---

# theory/models_computation/moving_height_blocks/L9777_native_first_block_weight

[[theory/models_computation/moving_height_blocks/_index|..]]

[[theory/models_computation/moving_height_blocks/L9777_native_first_block_weight/_proof|_proof]]: Native parity-prefix counting proves the first-block weight and Chernoff upper bounds.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) uses the
parity-prefix bijection on the actual initial height interval.

**Dependency roles.**
[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|L9733 supplies the affine block identity and full-carry control]].
The proof also derives the weaker carry allowance it uses directly.

The [[research/moving_height_block_potential/weighted_population|weighted population construction]]
needs an additional native estimate after the first boundary. A complete
first-block word already identifies at most one original in its height
interval; this theorem supplies no fresh independent bits there.

**Evidence.** The
[[theory/models_computation/moving_height_blocks/evidence/_index|shared checker]]
with `--weighted-only` checks the parity bijection, finite weighted sums,
full-carry transfers, controls, and rational constant comparisons. The
unbounded statement follows from the proof, not the finite panel.

## Roadmap

The first-block bounds are proved. The
[[theory/models_computation/moving_height_blocks/L9780_native_weighted_continuation/_index|later native weighted continuation remains open]].
