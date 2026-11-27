---
name: theory/g2_divergence/L4548_original_inverse_tail_price
title: "Original-source inverse tails have a finite attachment test"
desc: "An exact normal form includes original ternary divisibility, positivity and source price; each inverse tail has finitely many possible attachment times."
tags: []
sources: []
id: L4548
statement: |
  Let N>=3 be odd, n=8^N-5, 0<=t<=3N, t=3j+p with
  p in {0,1,2}, O=2j+p and b_p=(5,7,10)_p. Let V start in 0,
  have length l, weight v and carry c, and put H=3^v-c-2^l b_p.
  Then H is negative and odd. Every positive predecessor z with
  T^L(z)=T^t(n) and (u(z),d(z))<((n+1)/4,2) has a word
  1^d V of this form, with r=d+v-O>0, 3^O dividing H,
  W=(2^l(n+5)/2^t+H/3^O)/3^r positive odd, z=2^d W-1>0,
  and (W,d)<((n+1)/4,2). Conversely these conditions give the
  stated literal positive predecessor and original-order descent.
  For fixed V and phase p the admissible attachment times satisfy
  0<=2j+p<=v3(H), hence form a finite list without a time cutoff.
  The sufficient strict-leading guards and their exact thresholds
  in the proof also apply to any positive n of depth two with
  n=-5 modulo 2^t. They include paid merger classes N=3 and 9
  modulo 486, with words and source formulas given in the proof.
status: proved
tier: 0
depends_on: [L4546, L4547]
created: 2026-10-27T23:10:00Z
updated: 2026-10-27T23:25:00Z
---

# Original-source inverse tails have a finite attachment test

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4548_original_inverse_tail_price/_proof|_proof]]: Derivation of the full original divisibility, attachment bound, price threshold and two literal noncycle guards.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent review,
formal verification or whole-target solution is asserted.

**Dependency roles.** [[theory/g2_divergence/L4546_shadow_predecessor_odd_surplus/_index|L4546]] requires the positive odd surplus at every inverse length.
[[theory/g2_divergence/L4547_smooth_core_grand_orbit_minimum/_index|L4547]] excludes a pure all-odd paid predecessor using the forward smooth-core floor.

A finite attachment list for each tail does not bound tail length or prove
that any tail is paid for an arbitrary original source.

## How to verify

Read the [argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/evidence/_index|original-source evidence]] reconstructs the finite witnesses and literal controls;
quantified conclusions rest on the argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/original_ancestors/_index|original-ancestor construction]] identifies what this result supplies
and the remaining whole-target coverage gap. L528 remains open.
