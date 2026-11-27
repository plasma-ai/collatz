---
name: theory/g2_divergence/L9334_completion_quantized_clock
title: "A bounded-offset clock from completion quantization"
desc: "Matching finite completion limits constructs a cofinal clock on one fixed ordinary output with offset in (-1,0]; finite slope range would give full H2 transfer."
tags: []
sources: []
id: L9334
statement: |
  For positive integer shortcut 3x+1 orbits x_t=T^t(n), y_s=T^s(m), put
  P_x(t)=3^(O_x(t))/2^t, H_x(t)=(x_t+1)/P_x(t), K_x=lim H_x(t),
  and analogously for y, allowing infinite limits. Fix rational alpha>0.
  At every cut with H_y(0)<=alpha H_x(t)<K_y the clock
  s_t=max{s:H_y(s)<=alpha H_x(t)} exists, is nondecreasing, and gives
  y_(s_t)+1=a_t(x_t+1)+beta_t with
  a_t=alpha P_y(s_t)/P_x(t)>0 and -1<beta_t<=0.
  If x diverges, K_x is finite. Conditional on the clock having started,
  K_y>alpha K_x makes it eventually constant with a_t tending to zero;
  K_y=alpha K_x makes it defined on a tail and cofinal; and
  K_y<alpha K_x makes its defining set unbounded at a finite input cut,
  so it has no finite maximum thereafter. A finite K_y implies y diverges.
  Every defined edge is an exact affine branch identity, regardless of its
  advance. If the input is divergent H2, K_y=alpha K_x, and the slopes
  have finite eventual range, then the coefficients form a finite palette,
  the output advances are bounded, and the same ordinary output is divergent H2.
  No existence of a paid m, completion matching, or finite slope range is asserted.
status: proved
tier: 0
depends_on: [L683, L9335]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:57:48Z
---

# A bounded-offset clock from completion quantization

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9334_completion_quantized_clock/_proof|_proof]]: Monotone completion intervals give a literal output clock; their endpoint comparison determines cofinality and exposes the finite-slope obligation.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The construction fixes both ordinary
sources throughout; its completion matching and finite slope hypotheses are
not known for arbitrary divergent H2 inputs.

**Dependency roles.** [[theory/spine_potential/L683_garcia_tal_floor/_index|L683 gives finite completion on a divergent ordinary input]];
[[theory/g2_divergence/L9335_shallow_window_transport/_index|L9335 transfers the full H2 envelope when a finite palette is supplied]].

Read the [proof](_proof.md) and the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/completion_controls|ordinary and cousin controls]].
The linked controls include executable exact finite tests and separately
proved infinite statements about cousin cycles. They establish neither an
ordinary divergent example nor a uniform coefficient bound.

## Roadmap

The conditional construction is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/_index|coasting sketch]]
states the remaining original-source matching, slope, and reset-incidence gaps.
