---
name: theory/g2_divergence/L4514_even_reset_certificate_equivalence
title: "Even-edge resets certify an already bounded-run output"
desc: "Under finite real completion, free even-edge resets give a negative-strip certificate exactly for divergent outputs with eventually bounded odd runs."
tags: []
sources: []
id: L4514
statement: |
  Let x be an ordinary positive divergent shortcut 3x+1 orbit with
  sup_t x_t/P_x(t)<infinity. Let y be an ordinary positive output orbit,
  and assume finite real completion for y if y diverges. Then a certificate
  with the hypotheses of L4512, with output edge length one, exists on
  tails of x and y if and only if y diverges and eventually has uniformly
  bounded odd runs. The converse certificate can use rational slopes,
  strictly increasing cofinal input anchors, resets only at output even
  steps, bounded original normalized coefficients C=a*P_x/P_y, and
  odd-run reset budget G=0. It keeps the same ordinary source of y.
status: proved
tier: 0
depends_on: [L4512]
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:50:24Z
---

# Even-edge resets certify an already bounded-run output

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4514_even_reset_certificate_equivalence/_proof|_proof]]: Under finite real completion, free even-edge resets give a negative-strip certificate exactly for divergent outputs with eventually bounded odd runs.

***

**Standing.** Author-recorded proof, tier 0. No independent review is asserted.

Eventually bounded odd runs are a sufficient special case of H2. The result does not characterize general H2 or the quality of windows without internal resets.

## How to verify

The [proof](_proof.md) gives the exact argument and its scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared evidence]] recomputes the associated finite controls;
it does not establish an ordinary divergent input or the missing source supplier.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|whole-target descent sketch]] still requires an ordinary output
with the stated source budget and cofinal depth control for arbitrary H2 input.
