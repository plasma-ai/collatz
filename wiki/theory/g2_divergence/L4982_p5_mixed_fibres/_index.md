---
name: theory/g2_divergence/L4982_p5_mixed_fibres
title: 'Exact mixed P5 fibres and preservation of the zero phase'
desc: |
  Finite mixed cylinders have explicit real fibres, point counts and phase corrections.
tags: []
sources: []
id: L4982
statement: |
  In the normalized P5 coordinate u=(z+4)/36, use h_2(u)=9u/8
  on u=0 mod8 and h_3(u)=(27u-1)/16 on u=3 mod16. For a word w of n>=1
  letters write h_w(u)=(3^K u-A_w)/2^J and a_w=2^J/3^K. With I=[0,1/11],
  its compatible real-gap fibre is exactly Gamma_w=A_w/3^K+a_w I.
  For each already integral word this fibre is nonempty; the ordinary terminal
  D guard is u_n>=1 and u_n!=1 mod4. The congruence-guarded product of
  2-adic Haar measure and real length, summed over words, is
  (3/44)(4/27)^n. For every integer M>=1, let F_n(M) count the ordinary
  sources in [1,M] that follow n integral branches and pass the terminal guard.
  Then F_n(M) equals
  (3M/4)(3/16)^n+D_n(M), where D_n is the exact signed CRT rounding sum
  specified in the proof. The real-weighted count is
  (3M/44)(4/27)^n+E_n(M), with |D_n|<3*2^n and
  |E_n|<(3/11)(40/27)^n. Point normalization restores the literal count.
  For any chosen gaps, integer differences equal shadow differences plus
  gap differences; retaining this correction preserves the selected zero
  fibre. These identities assert no uniform smallness of the signed errors.
status: proved
tier: 0
depends_on: [L4978]
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:46:02Z
---

# Exact mixed P5 fibres and preservation of the zero phase

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4982_p5_mixed_fibres/_proof|_proof]]: Exact branch, fibre and CRT formulas preserve ordinary counts and expose the missing estimate.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) establishes the stated
scope; neither infinite P5 exclusion nor L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/L4978_p5_normalized_carry_decoder/_index|L4978 supplies the ordinary predecessor lattice and normalized maps]].

## Roadmap

The stated proposition is complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/_index|The marked-run sketch]]
retains the full signed arithmetic estimate and the separate fixed-source
H2 count as open inputs.

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/evidence/_index|the exact finite checks]]. The checks have the declared finite scope and do not certify
a uniform asymptotic bound.
