---
name: theory/g2_divergence/L4955_p5_log_valuation_potential_barrier
title: "A coefficient barrier for linear P5 log-and-valuation potentials"
desc: |
  L4955: Exact ternary replenishment and binary release force every bounded-correction
  pointwise potential in the stated class to retain the elementary logarithmic coefficient.
tags: []
sources: []
id: L4955
statement: |
  Let g_d(z)=2^d(2z-1)/3^d and D={z>=4:v2(z) in {2,3}}.
  Let H:D->R be bounded and let kappa,a,b be real constants. Suppose
  Phi(z)=kappa*log2(z+4)+a*v3(z+4)+b*v2(z+4)+H(z) satisfies
  Phi(z)-Phi(g_d(z))>=d for every d in {2,3} and every z in D
  whose inverse g_d(z) is an integer in D. Then a<=0, b>=0, and
  kappa>=2/log2(9/8)=1/(log2(3)-3/2). This conclusion concerns
  only the displayed pointwise potential class.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T09:40:00Z
updated: 2026-10-27T09:49:46Z
---

# A coefficient barrier for linear P5 log-and-valuation potentials

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4955_p5_log_valuation_potential_barrier/_proof|_proof]]: L4955: complete author-recorded argument with its scope and controls.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No independent
review is claimed. This claim does not prove P5 exclusion or L528.

**Scope.** This tests the local potential supplier for the longer
past windows. It is not an obstruction to every absolute count or to the
factorial and separated-band constructions.

The [proof](_proof.md) gives the full argument. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/epoch_potentials|research account locates the remaining arithmetic obligation]]
retains its finite witnesses and controls.

## Roadmap

The stated potential class is ruled out as an improvement of the
elementary coefficient. Reopening requires control of cumulative carries
beyond this pointwise bounded-correction class.

**How to verify.** Read the proof. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/cross_scale_counts/evidence/_index|exact evidence checks the stated finite witnesses]]
reconstructs its inputs without relying on cached success. Those checks do not
establish an infinite counting estimate.
