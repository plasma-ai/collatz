---
name: theory/g2_divergence/L9388_fixed_gauge_return_reset
title: "Fixed-gauge pole and strip returns require level resets"
desc: "A moving positive cone forces cofinal exact poles, and bounded short-insertion strip returns, to revisit bounded levels."
tags: []
sources: []
id: L9388
statement: |
  Let x_t,y_t be positive integer shortcut Collatz orbits. Fix an odd
  integer K>=1 and an integer j_0. Put j_{t+1}=j_t+(x_t mod 2)
  -(y_t mod 2), q_t=3^j_t and E_t=q_t(y_t+1)-K(x_t+1).
  The cone q>=K, E>=(q-K)/2 is preserved whenever q' remains >=K.
  If K is not a power of three and E_t=0 cofinally, then q_t<K
  cofinally; for K=7 this means j_t<=1 cofinally.
  If every sufficiently late insertion (x_t even, y_t odd) has
  v2(y_t+1)<=H for a fixed H>=1, and E_t>0>E_{t+1} cofinally,
  then q_t<4K(3/2)^H cofinally. For K=7 the depth hypothesis can
  be dropped: cofinal such crossings imply q_t<108, hence j_t<=4,
  cofinally.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:45:00Z
updated: 2026-10-28T07:02:37Z
---

# Fixed-gauge pole and strip returns require level resets

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L9388_fixed_gauge_return_reset/_proof|_proof]]: Exact branch budgets yield a moving cone and a strip escape bound; three rational recurrences remove the depth hypothesis for gauge seven.

***

**Standing.** Author-recorded proof, tier 0. The
[argument](_proof.md) gives necessary conditions on actual paid paths,
not a prohibition on recurrence. No independent examination or Lean
warrant is claimed.

**Role.** The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/pole_renewal|pole-renewal construction]]
must allow these resets while retaining one ordinary output and a full
depth bound. It may have unbounded excursions between resets.

## Roadmap

The stated reset conditions are proved. Existence of a cofinal return
path is open. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/infinite_affine_transport/evidence/_index|shared evidence replays the three exact strip recurrences and native controls]];
the uniform conclusions follow from the written cone argument.
