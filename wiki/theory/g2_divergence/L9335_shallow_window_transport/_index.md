---
name: theory/g2_divergence/L9335_shallow_window_transport
title: "Exact shallow windows and a frequency consumer for H2"
desc: "Full H2 transfers along cofinal logarithmic windows with one finite exact palette; summable edge defects give a sufficient quantitative checkpoint count."
tags: []
sources: []
id: L9335
statement: |
  Put d(z)=v2(z+1) and D_x(t)=sup_{h>=0}(3d(x_(t+h))-2h) for the
  positive shortcut 3x+1 map. Let x=T^t(n) and y=T^s(m) be fixed
  divergent ordinary orbits. Fix a finite rational affine palette with
  positive slopes. There is a palette-dependent constant C such that if
  cofinally many input anchors t have D_x(t)<=V and admit pointwise
  transport into y throughout the following ceil(21 log2(x_t+2))+C
  input steps, with nondecreasing output clocks cofinal at the anchors
  and every edge an exact affine branch identity, then y is H2.
  Windows may have unrelated output starting times, but use the same
  m and palette. For a full pointwise bridge allowing nonexact edges,
  suppose all slope ratios are 2,3-units and s_t=O(t+1). If for some
  V,p,c>0 and arbitrarily large integers T the number of t in [T,2T)
  with D_x(t)<=V and x_t<=(T+1)^p is at least
  c T^(133/143) log(T+2), then y is divergent H2.
  Qualitative H2 alone is not asserted to supply this count.
status: proved
tier: 0
depends_on: [L4506, L4543, L9333]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T02:57:48Z
---

# Exact shallow windows and a frequency consumer for H2

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9335_shallow_window_transport/_proof|_proof]]: Finite phase normalization and a ternary logarithmic run cutoff convert exact finite windows into full-future depth control.

***

**Standing.** Author-recorded by Plasma AI, tier 0. This transfers an actually supplied
fixed-output bridge. It supplies neither the bridge nor the checkpoint count.

**Dependency roles.** [[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 identifies H2 with cofinal bounded full depth envelopes]];
[[theory/g2_divergence/L4543_finite_palette_depth_transfer/_index|L4543's repeated-state argument bounds output odd runs under exact normalized transport]];
[[theory/g2_divergence/L9333_pointwise_transport_variation/_index|L9333 bounds the number of nonexact edges under a linear clock]].

Read the [proof](_proof.md). The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/sparse_formal_tape|sparse formal control]]
explains why a separate supply theorem is necessary.

## Roadmap

The conditional consumer is complete at author standing. Arbitrary ordinary
H2 coverage and a paid output construction remain open in the
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/pointwise_coasting/_index|coasting sketch]].
