---
name: theory/g1_tower/L3736_complete_return_energy_overrun
title: A normalized saving is erased by a complete integer return
desc: At the single ternary source 3, an exact normalized time-degree-seven bidisk multiplier improves cut two but costs more than the uncorrected graph after the complete even return at cut five.
tags: []
sources: []
id: L3736
statement: |
  Let x_t be the positive shortcut 3x+1 orbit of n=3,
  F_M=sum_(t<M)s^t u^x_t, E_M(h)=||h||_2^2+||hF_M||_2^2,
  and beta=(3-sqrt(5))/2. The normalized time-Hardy function
  h=1/(1+beta s u^2) has, for every M>=2,
  E_M(h)=((7M+1)+(1-3M)beta)/5. In particular E_2(h)=3-beta<3
  but E_5(h)=(36-14beta)/5>6. The bidisk polynomial
  h_8=sum_(k=0)^7(-beta)^k s^k u^(2k), h_8(0,0)=1,
  also has E_2(h_8)=-317808+832039 beta<3 and
  E_5(h_8)=-744192+1948336 beta>6. Cut five includes all three
  even states 8,4,2 after the odd run 3,5. Thus its changed complete
  metric can erase the earlier saving; no cumulative H1 bound is refuted.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:16:32Z
updated: 2026-10-28T04:00:27Z
---

# A normalized saving is erased by a complete integer return

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3736_complete_return_energy_overrun/_proof|_proof]]: The exact source trajectory has one matching positive-lag increment; full rational and finite-polynomial norms expose the return forcing without a lost normalization.

[[theory/g1_tower/L3736_complete_return_energy_overrun/evidence/_index|evidence/]]: Exact quadratic-field products, a rational isolating interval and complete infinite-tail summation independently verify the normalized source-3 return overrun.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) sums the
entire geometric tail and separately derives the finite polynomial values.
The [evidence](evidence/_index.md) recomputes all product coefficients in
Q(beta) and certifies the strict inequalities by a rational isolating
interval. No sampled norm or truncated product is used.

**Role.** This is a first test for transporting the
[[theory/g1_tower/L3735_centered_outer_corrections/_index|normalized finite-cut Gram saving]]
through a return. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/dilation_transport|complete forcing-minus-saving identity]]
must use the new metric and retain its signed forcing. An eventual cycle
in this example is compatible with a bounded later periodic correction.
The
[[theory/g1_tower/L3737_relative_return_transport/_index|complete relative-return correction]]
gives a new normalized multiplier whose full cut-five energy is below six.
It repairs this specified test while leaving the cumulative H1 estimate open.

## Roadmap

The counterexample to free persistence of a saving is closed. It does
not assert that later corrections cannot pay the return, or that a
cofinal estimate for an actual H1 source is false.
