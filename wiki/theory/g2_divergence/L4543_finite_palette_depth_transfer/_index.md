---
name: theory/g2_divergence/L4543_finite_palette_depth_transfer
title: "Finite exact palettes transfer the full depth envelope"
desc: "A synchronous exact palette with N positive unit slopes and offsets gives D_Y(t)<=D_X(t)+5N without word completeness."
tags: []
sources: []
id: L4543
statement: |
  Let X_t,Y_t be positive shortcut Collatz orbits with exact normalized
      coefficients satisfying Y_t=A_t X_t+B_t and rule (N) in the proof,
      with A_t>0 a rational 2-adic unit and B_t 2-adically integral.
      If at most N distinct coefficient pairs occur, then for every t,
      D_Y(t)<=D_X(t)+5N, where D_Z(t)=sup_{h>=0}(3v2(Z_(t+h)+1)-2h).
      Thus a divergent H2 input supplies a divergent H2 output. The
      conclusion holds on tails when the finite-palette hypothesis is
      eventual. In particular, for an odd n>=3, h=(n-1)/2 and the exact same-clock
      identity x_t+1=A_t(y_t+1)+C_t, A_t=2*3^(O_x(t)-O_y(t)),
      eventual finite range of C_t implies that divergent H2 n has
      divergent H2 h.
status: proved
tier: 0
depends_on: [L4506]
created: 2026-10-27T20:40:00Z
updated: 2026-10-27T20:52:49Z
---

# Finite exact palettes transfer the full depth envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4543_finite_palette_depth_transfer/_proof|_proof]]: A synchronous exact palette with N positive unit slopes and offsets gives D_Y(t)<=D_X(t)+5N without word completeness.

***

**Standing.** Author-recorded by Plasma AI, tier 0. No independent
review, formal verification, or whole-target solution is asserted.

The H2 conclusion uses [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506, which identifies H2 with cofinal bounded full depth envelopes]]. No coefficient path or paid source is supplied by this consumer.

## How to verify

Read the [argument](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/evidence/_index|exact evidence]] checks the stated finite examples
and controls. Quantified conclusions rest on the argument, not on a finite search.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/paired_source_charge/_index|paired-source argument]] explains the implication for
original-source descent and the missing coverage. L528 remains open.
