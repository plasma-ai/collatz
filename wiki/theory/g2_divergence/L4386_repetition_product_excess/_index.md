---
name: theory/g2_divergence/L4386_repetition_product_excess
title: "Repetition products require excess prime valuation"
desc: "Full projective content and simultaneous divisibility remove the apparent raw ternary gain; a fixed-seed conditional Subspace argument also handles bounded period length."
tags: []
sources: []
id: L4386
statement: |
  For a positive shortcut Collatz seed x_0 and an actual prefix W of length
  w with a odd steps, followed by U of length u>=1 with b odd steps,
  write T^w(x)=(3^a x+E_W)/2^w and T^u(y)=(3^b y+E_U)/2^u.
  Set D=2^u-3^b, Q=3^a D, N=2^w E_U-E_W D, x'=N/Q,
  V=Qx_0-N, and suppose N,V are nonzero. Let nu=v_2(V), tau=v_3(N),
  r=v_3(x_0), g=3^min(a,tau), H=max(3^a2^u,3^(a+b),|N|)/g.
  Then x' has itinerary W U^infinity, nu is its maximal parity agreement
  with x_0, and the full Subspace local-form product is
  Pi=2^(-nu)|N|3^(-tau)>=|x'|/(|x_0-x'|3^e),
  where e=max(0,tau-a-r). If 3^b>2^u, this is at least
  1/((3x_0+1)3^e). A nonperiodic positive integer orbit admits no infinite
  sequence of such approximants with H tending to infinity,
  nu-u tending to infinity and Pi<=H^(-epsilon) for one fixed epsilon>0.
  No H2 supply of these hypotheses is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:09Z
---

# Repetition products require excess prime valuation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4386_repetition_product_excess/_proof|_proof]]: Full projective content and simultaneous divisibility remove the apparent raw ternary gain; a fixed-seed conditional Subspace argument also handles bounded period length.

***

**Standing.** Author-recorded proof, tier 0.
No independent verification or Lean warrant is claimed. This does not settle L528.

The only external theorem used is the published [[../library/adamczewski_bugeaud_2007_digit_complexity/_index|Subspace Theorem stated as Theorem E in Adamczewski--Bugeaud (2007)]]. Its digit-complexity theorem is not applied to a parity tape.

The [argument](_proof.md) states the exact hypotheses and limitations.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/selected_cosets|The selected-coset sketch explains the remaining whole-target input]].

**How to verify.** Read the argument and, from the repository root, run
`uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/main.py`.
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/weighted_completion/evidence/_index|The evidence page states the checked finite domains and arithmetic model]].
The infinite statements rest on the written deductions, not on finite samples.

## Roadmap

The conditional repetition consumer is complete at author standing. No H2 extraction of its small-product and agreement hypotheses is known here.
