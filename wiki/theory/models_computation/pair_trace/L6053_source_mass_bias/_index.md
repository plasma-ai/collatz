---
name: theory/models_computation/pair_trace/L6053_source_mass_bias
desc: "Exact actual-source mass and slack identities retain a strict ternary deficit and the exit-root flux."
tags: []
sources: []
id: L6053
statement: |
  Let D be a nonempty subset of positive integers closed under T and
  every positive integer predecessor. Suppose L(a)>a,
  L(2a)=2L(a), and L((2a-1)/3)=(2/3)L(a) when a=2 mod 3.
  For s>1 set F(s)=sum_D L(a)^(-s) and
  G(s)=sum_D (L(a)-a)L(a)^(-s-1), with F_2,G_2 restricted to a=2 mod 3.
  These sums converge absolutely and, for c_s=(2^s-1)/3^s,
  F_2(s)=c_s F(s), G_2(s)=c_s G(s)-(1/2)F_2(s+1).
  For a predecessor tree with acyclic root b that exits the tree,
  the additional terms are -(2/3)^s L(b)^(-s) and
  -(2/3)^s (L(b)-b)L(b)^(-s-1), respectively.
  The physical-cutoff and moving-band identities in the proof hold exactly.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:58:00Z
updated: 2026-10-28T00:12:18Z
---

# theory/models_computation/pair_trace/L6053_source_mass_bias

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6053_source_mass_bias/_proof|_proof]]: Exact actual-source mass and slack identities retain a strict ternary deficit and the exit-root flux.

[[theory/models_computation/pair_trace/L6053_source_mass_bias/evidence/_index|evidence/]]: Check actual root-source masses, every physical band flux and unchanged labels on nested trees.

***

The [proof](_proof.md) states the complete conventions, integer inputs, and scope. Standing is author-recorded, tier 0; no independent examination or Lean warrant is asserted.

[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/source_entry/arithmetic_selection/_index|The arithmetic-selection sketch]] explains how this result constrains the still-open fixed-source JOIN construction.

## Roadmap

The stated result is established at author standing. The original-source supplier, the signed annular estimate and nontrivial positive-cycle exclusion remain open. The claim does not supply a universal gaining head.
