---
name: theory/models_computation/pair_trace/L6068_haar_mean_transfer
desc: "Literal transfer of the subcritical ternary Haar Green mean to every positive integer interval fails."
tags: []
sources: []
id: L6068
statement: |
  For T(x)=x/2 on even x and (3x+1)/2 on odd x, let
  K g(x)=2^(-3/2)g(2x)+(3/2)^(3/2)1_(x=2 mod 3)g((2x-1)/3)
  and G(x)=sum_{t>=0}K^t 1(x) on positive integers.
  Put m=(1+sqrt(3))/(2sqrt(2)), the ternary Haar multiplier.
  The proposed claim is that sum_{x=1}^B G(x)<=B/(1-m)
  for every positive integer B.
status: refuted
tier: 0
depends_on: [L6066]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:11:19Z
---

# theory/models_computation/pair_trace/L6068_haar_mean_transfer

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6068_haar_mean_transfer/_refutation|_refutation]]: Exact positive finite sum at height 4616 exceeds the ternary Haar mean.

[[theory/models_computation/pair_trace/L6068_haar_mean_transfer/evidence/_index|evidence/]]: Exact executable checks and scope for L6068.

***

The claim is refuted at B=4616. An exact rational lower kernel,
restricted to that height and depths through 128, already has average
greater than 37, whereas 1/(1-m)<30. The contradiction preserves all
source guards and only removes positive contributions.

**Dependency role.** [[theory/models_computation/pair_trace/L6066_green_source_flux/_index|L6066 gives the pointwise-finite integer Green sum]] used in the statement.

## Verification

Author-recorded refutation, tier 0. Read [_refutation.md](_refutation.md).
From the repository root run
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6068_haar_mean_transfer/evidence/main.py`.
The exact integer recurrence recomputes its finite lower bound; cached
outputs are not inputs.

## Roadmap

The displayed constant transfer is refuted. An arbitrary larger
constant in an O(B) lattice total, or an o(B^s) nonperiodic total,
remains open in [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/green_boundary|the signed Green boundary sketch]].
