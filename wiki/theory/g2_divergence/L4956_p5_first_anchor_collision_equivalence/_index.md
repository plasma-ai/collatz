---
name: theory/g2_divergence/L4956_p5_first_anchor_collision_equivalence
title: "A first-anchor collision criterion equivalent to P5 exclusion"
desc: |
  L4956: Restricting the past to the first anchor of one fixed source gives an exact
  second-factorial criterion, with no strict-weakening claim.
tags: []
sources: []
id: L4956
statement: |
  For each fixed positive z_0 in D, follow its P5 prefix through all D
  anchors up to the first exit, or indefinitely. Let P_b^{z_0} be the
  singleton containing its first anchor in [2^b,2^(b+1)), if it has one,
  and empty otherwise. Keep the full future F_b of L4250. For b>=3
  sum r_b^{z_0}(t)=#{(a,p) in F_b x P_b^{z_0}:a-p=t} over b<=B
  to obtain R_B^{z_0}(t), and put C2^{z_0}(B)=sum_t (R_B^{z_0}(t))_2.
  There is no infinite positive P5 orbit if and only if for every fixed
  z_0 in D one has C2^{z_0}(B)=o(B^2). Each pair mass is at most
  |F_b| because |P_b^{z_0}|<=1. This does not bound the original
  unrooted collision count or assert that the little-o condition holds.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:49:46Z
---

# A first-anchor collision criterion equivalent to P5 exclusion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4956_p5_first_anchor_collision_equivalence/_proof|_proof]]: L4956: complete author-recorded argument with its scope and controls.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
review is claimed. This claim does not prove P5 exclusion or L528.

**Scope.** The full future convention is the one in
[[theory/g2_divergence/L4250_p5_translation_energy_criterion/_index|L4250's integer band sets]].
The rooted past is deliberately different. The equivalence is proved here,
without using an unproved collision estimate.

The [proof](_proof.md) gives the full argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/windows_counts|research account locates the remaining arithmetic obligation]]
retains its finite witnesses and controls.

## Roadmap

The equivalence is complete. The source-specific carry correlation of
these first anchors with the complete future cylinders remains open. A
singleton past cardinality alone still permits one zero hit in every band.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/evidence/_index|exact evidence checks the stated finite witnesses]]
reconstructs its inputs without relying on cached success. Those checks do not
establish an infinite counting estimate.
