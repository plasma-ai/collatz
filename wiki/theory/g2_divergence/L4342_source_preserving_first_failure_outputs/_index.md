---
name: theory/g2_divergence/L4342_source_preserving_first_failure_outputs
title: Exact primitive outputs for source-preserving first failures
desc: |
  Exact primitive outputs for source-preserving first failures.
tags: []
sources: []
id: L4342
statement: |
  Let n>=1. Use n+1 simultaneous source-null circuits in a weighted prefix dictionary
  on P_T,...,P_(T+S), with odd period determinant delta. Let G cancel
  evaluated shifts 0,...,n and retain source coefficient delta*a_(T+S+j),
  and let U be source-null with normalized evaluation delta at j=n and
  zero at j<n. For every odd nonzero m, G+mU is genuine and first fails
  at n. Writing L=T+S+n and h=gcd(a_L,m), its complete content is
  abs(delta)*h and its primitive output, up to sign, is
  (a_L/h,2^L*(m/h)-(a_L/h)*z). Its primitive dyadic precision is exactly L.
  In particular the unit target has Q<=2^L/a_L, which tends to zero on a
  divergent ternary orbit whenever E_L/a_L is bounded.
status: proved
tier: 0
depends_on: [L4341]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:56:03Z
---

# Exact primitive outputs for source-preserving first failures

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4342_source_preserving_first_failure_outputs/_proof|_proof]]: Exact argument, full coefficient accounting and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is asserted.

**How to verify.** Read [[theory/g2_divergence/L4342_source_preserving_first_failure_outputs/_proof|the complete proof and its control scope]]. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/evidence/_index|The finite evidence]] reconstructs the stated witnesses from exact inputs. It does not establish divergence or replace the universal argument.

## Roadmap

The stated lemma is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/_index|The same-source supplier sketch]] still owes useful primitive height and does not settle L528.
