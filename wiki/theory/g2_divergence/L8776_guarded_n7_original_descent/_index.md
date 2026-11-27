---
name: theory/g2_divergence/L8776_guarded_n7_original_descent
title: "A ternary guard supplies a cheaper original N7 ancestor"
desc: "One fixed 57-step literal word pays the original odd-part order on an infinite ternary congruence class."
tags: []
sources: []
id: L8776
statement: |
  Put Q=3^33 and B=1168221333423. For every positive integer n with
  v2(n+1)=2 and Q dividing 2^47*n+B, the number W=(2^47*n+B)/Q is
  positive odd, m=2^9*W-1 satisfies T^57(m)=T(n), and
  (u(m),d(m))=(W,9)<((n+1)/4,2). The literal word is
  111111111011101011111000011101010001110111001000100110100.
  Equivalently n=2097147+8*Q*s and m=27183615+2^59*s for s>=0.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:20:09Z
updated: 2026-10-28T01:28:41Z
---

# A ternary guard supplies a cheaper original N7 ancestor

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8776_guarded_n7_original_descent/_proof|_proof]]: Author-recorded argument, with exact hypotheses and controls.

***

**Standing.** Author-recorded by Plasma AI, tier 0. This is a complete
argument at its stated scope, with no independent review or formal verification.
It is not a proof of L528.

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/evidence/_index|local exact evidence]]
replays the finite witnesses and controls; it does not replace the quantified
argument or supply the missing original-source selector.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/_index|original-source contour sketch]] explains this result's role
and its limits in the proposed descent. The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/limits|failure and scope
analysis]] records the still-open forcing implication.
