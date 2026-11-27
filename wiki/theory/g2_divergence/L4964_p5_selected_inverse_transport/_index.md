---
name: theory/g2_divergence/L4964_p5_selected_inverse_transport
title: "Guarded inverse transport of selected P5 matchings"
desc: |
  L4964: A shared integral inverse branch preserves matching quotients and
  phase polynomials but changes real intervals, windows and moduli.
tags: []
sources: []
id: L4964
statement: |
  Use the complete P5 sets and selected graph of L4962, restricted to
  b>=5, and m=4*3^ell with ell>=3. Every past endpoint p has a unique
  first continuing depth d in {2,3}. For each selected edge let
  a'=2^d(2a-1)/3^d, p'=2^d(2p-1)/3^d, m'=2^(d+1)m/3^d.
  These endpoints are ordinary integers at least four, of exact depth d,
  with future target L_b+d+1 and past target K_b-d respectively, lying
  in the exact interval g_d(I_b). The maps on both coordinate roles are
  well-defined and injective on the selected graph, and
  (a'-p')/(4m')=(a-p)/(4m). Hence all ordered matchings and all their
  polynomials in these edge quotients are preserved on the image graph.
  If W is the real interval width, then m'/W'=m/W and
  L'log(2)+K'log(3)-log(W')=Llog(2)+Klog(3)-log(W).
  No closure on the original dyadic family or contraction is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:40:00Z
updated: 2026-10-27T15:02:25Z
---

# Guarded inverse transport of selected P5 matchings

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4964_p5_selected_inverse_transport/_proof|_proof]]: L4964: The continuing ternary branch is unique and its affine action
preserves both coordinate exclusions and the selected translation quotient.

***

**Standing.** Author-recorded proof, tier 0. The construction supplies no
uniform count estimate. Its definition uses the complete ordinary sets of
[[theory/g2_divergence/L4962_p5_selected_zero_consumer/_index|the selected-zero consumer]],
and its [proof](_proof.md) retains the changed guards explicitly.

The image uses branch-dependent moduli and affine images of intervals.
Replacing it by the original family at smaller dyadic bands is invalid.
A literal example in band 27 sends (245938856,191097320) to
(145741544,113242856), in different bands; the new past value also
fails its new band's original past window.

## Roadmap

The transport identity is complete at author standing. To use it for
[[theory/g2_divergence/L4963_p5_selected_block_bound/_index|the open block estimate]],
one must control the enlarged family with its affine intervals and history
surpluses, or obtain signed cancellation without that replacement.
The unchanged quotient and resolution ratios alone give no damping.
The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/evidence/_index|finite evidence verifies transport, coordinate injectivity and the closure failures]].
