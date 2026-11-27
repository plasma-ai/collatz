---
name: theory/g2_divergence/L4339_primitive_prefix_pullback_content
title: Full primitive content under prefix pullback
desc: |
  Full primitive content under prefix pullback.
tags: []
sources: []
id: L4339
statement: |
  Let a_T be odd, 2^T y=a_T z+E_T, and let an integer row pulled back
  from the state y have complete coordinates F=(a_T A,E_T A+2^T B).
  Assume its leading coordinate is odd. If c=gcd(A,B)>0 and
  (A',B')=(A/c,B/c), then the entire numerical content of F is
  c*h, where h=gcd(a_T,A'y+B'). Its primitive coordinates are
  (a_T A'/h,(E_T A'+2^T B')/h). For the ternary map only the additional
  factor h is three-primary; the full local content c is unrestricted.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:48:26Z
---

# Full primitive content under prefix pullback

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4339_primitive_prefix_pullback_content/_proof|_proof]]: Exact argument, full coefficient accounting and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is asserted.

**How to verify.** Read [[theory/g2_divergence/L4339_primitive_prefix_pullback_content/_proof|the complete proof and its control scope]]. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/evidence/_index|The finite evidence]] reconstructs the stated witnesses from exact inputs. It does not establish divergence or replace the universal argument.

## Roadmap

The stated lemma is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/_index|The same-source supplier sketch]] still owes useful primitive height and does not settle L528.
