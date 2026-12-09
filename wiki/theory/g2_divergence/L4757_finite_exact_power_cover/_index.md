---
name: theory/g2_divergence/L4757_finite_exact_power_cover
title: Complete exact-power boundary cover through ten to the twentieth
desc: A complete parameter-cylinder computation excludes the stronger future threshold on a finite interval and finds the exact maximum future time.
tags: []
sources: []
id: L4757
statement: |
  Put D={z>=4:v_2(z) in {2,3}}, f_d(z)=(3^d*z+2^d)/2^(d+1),
  and Z_a=7*(3^(3*a+2)-1)/22. For every integer a with
  6<=a<=10^20, a=1 modulo 5 and Z_a in D, the time fut(Z_a)
  of complete blocks staying in D is finite and is less than 4*a.
  The exiting block is not counted. There are exactly
  7500000000000000000 such parameters. The maximum future time is
  88, attained at a=83595597297259039846, with accepted depth word
  32222322232322333333222222, terminal depth 2 and next depth 4.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T11:41:20Z
updated: 2026-12-09T08:08:24Z
---

# Complete exact-power boundary cover through ten to the twentieth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4757_finite_exact_power_cover/_proof|_proof]]: An exact scaled isometry partitions every admissible parameter into a group exit or a singleton with a checked ordinary future.

***

**Standing.** Author-recorded computation-backed proof, tier 0. Its
essential executable evidence recomputes the complete cover; stored
success output is not a certificate. No independent review or Lean
warrant is claimed.

The [proof](_proof.md) explains the partition and its termination.
Two implementations of the finite cover agree on the singleton leaves,
the maximum and its witness. They are consistency checks, not independent
adversarial verification.

This extends the finite interval available to the
[[theory/g2_divergence/L1024_runwise_boundary_future_bound/_index|runwise consumer]].
It supplies no asymptotic estimate in a and does not settle arbitrary
fixed-parameter switching outside the displayed interval.

## Roadmap

The stated finite exact parameter-cylinder cover is closed at author standing (tier 0; no independent review or Lean formalization). Obtaining an asymptotic estimate in $a$ and handling arbitrary fixed-parameter switching outside the covered finite interval remain open.
