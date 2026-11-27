---
name: theory/g2_divergence/L4951_p5_factorial_separated_consumers
title: "Factorial and separated-band P5 counting criteria"
desc: |
  L4951: Exact falling-factorial counts and separated original translations give
  alternative sufficient consumers; their uniform estimates remain open.
tags: []
sources: []
id: L4951
statement: |
  Use the complete integer sets F_b,P_b and translations r_b(t) of L4250,
  for b>=3. Put R_B(t)=sum_(b=3)^B r_b(t), S_B=R_B(0), and
  C^(r)_B=sum_t (R_B(t))_r for integer r>=2, with (u)_r the falling
  factorial (zero for integers 0<=u<r). Then (S_B)_r<=C^(r)_B and
  S_B<=r-1+(C^(r)_B)^(1/r). In particular C^(r)_B=o(B^r) excludes
  infinite positive P5. For every real rho>1 the separate condition
  D_rho(B)=2 sum_(3<=b<c<=B,c>=rho*b) sum_t r_b(t)r_c(t)=o(B^2)
  also excludes infinite positive P5. For r=3 the exact correction is
  C^(3)_B=sum_t R_B(t)^3-3 sum_t R_B(t)^2+2 sum_b |F_b||P_b|.
  No asserted little-o estimate is part of the conclusion.
status: proved
tier: 0
depends_on: [L1016]
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:49:46Z
---

# Factorial and separated-band P5 counting criteria

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4951_p5_factorial_separated_consumers/_proof|_proof]]: L4951: complete author-recorded argument with its scope and controls.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
review is claimed. This claim does not prove P5 exclusion or L528.

**Dependency role.**
[[theory/g2_divergence/L1016_p5_dyadic_joint_hit_criterion/_index|L1016 supplies eventual P5 band occupancy]]
for the two conditional exclusions. The finite counting identities are proved
here for arbitrary labelled sets. The notation agrees with
[[theory/g2_divergence/L4250_p5_translation_energy_criterion/_index|L4250's second factorial criterion]];
its inequality is not an additional premise.

The [proof](_proof.md) gives the full argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/windows_counts|research account locates the remaining arithmetic obligation]]
retains its finite witnesses and controls.

## Roadmap

The consumers are complete. The live suppliers are C^(3)_B=o(B^3) and
D_rho(B)=o(B^2), with every affine guard and the original integer translation
retained. Neither estimate has been proved or refuted.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/evidence/_index|exact evidence checks the stated finite witnesses]]
reconstructs its inputs without relying on cached success. Those checks do not
establish an infinite counting estimate.
