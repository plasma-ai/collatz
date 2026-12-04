---
name: theory/g2_divergence/L4983_shallow_pd_small_cocycle
title: 'Many shallow-pd checkpoints with a small rooted cocycle'
desc: |
  A parametric ordinary family refutes a depth-only positive charge per distinct pd checkpoint.
tags: []
sources: []
id: L4983
statement: |
  For every r>=1 put m=6r+3 and let t be the least nonnegative residue
  (14+2^m)*(3^(2r+1))^(-1) modulo 2^(m+1). Let
  z_i=9^i*8^(r-i)*t-4 for 0<=i<=r. These are strictly increasing positive
  ordinary block anchors reached from the one source z_0-1 in 3r shortcut
  steps. Every z_i-1 is globally pd: its depth is two for i<r and one for
  i=r. For the actual prefix let O_h count its odd steps, A_h=2^h/3^O_h and
  B_h=sum_(s<h,T^s(z_0-1) even) A_s. With Z_h=T^h(z_0-1)+1,
  A_h Z_h=z_0+B_h,
  A_(3r)=(8/9)^r, B_(3r)=4(1-(8/9)^r), and
  0<ln((z_0+B_(3r))/z_0)<4/z_0 tends to zero as r tends to infinity.
  Thus r+1 distinct globally pd checkpoints of depth at most two do not
  admit a source-independent positive charge each from this prefix cocycle.
  The original source varies with r; no fixed-source H2 count, charge only
  on actual common-core boundary events, or full-future cost bound is refuted.
status: proved
tier: 0
depends_on: [L4954]
created: 2026-10-28T01:30:00Z
updated: 2026-10-28T01:46:02Z
---

# Many shallow-pd checkpoints with a small rooted cocycle

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4983_shallow_pd_small_cocycle/_proof|_proof]]: An explicit CRT tail gives global pd guards while the actual prefix cocycle has vanishing relative cost.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean warrant is asserted. The [proof](_proof.md) establishes the stated
scope; neither infinite P5 exclusion nor L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/L4954_rooted_shallow_pd_consumer/_index|L4954 supplies the pd convention and the universal finite-tail estimate used to certify the entire future]].

## Roadmap

The stated proposition is complete. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/_index|The marked-run sketch]]
retains the full signed arithmetic estimate and the separate fixed-source
H2 count as open inputs.

**How to verify.** Read the proof and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/selected_zero/band_selection/complete_prefix/type_transfer/zero_fibre/marked_runs/evidence/_index|the exact finite checks]]. The checks have the declared finite scope and do not certify
a uniform asymptotic bound.
