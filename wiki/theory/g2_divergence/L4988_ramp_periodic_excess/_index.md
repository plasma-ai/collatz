---
name: theory/g2_divergence/L4988_ramp_periodic_excess
title: 'Exact periodic excess for the increasing-run word'
desc: |
  Classifying repeated overlaps gives an exact global maximum despite arbitrarily long periods.
tags: []
sources: []
id: L4988
statement: |
  Let W=product_(j>=1)(2^j3), indexed from zero. Let L(t) and K(t)
  be the sum of d+1 and d, respectively, in its first t symbols. For every
  integer p>=1 and p-periodic factor W[s:e] with e-s>p,
  L(e)-K(s+p)log_2(3) <= 1705-1022log_2(3).
  Equality is attained at s=464, e=558, p=32. Thus this is the exact
  maximum over all such finite factors and all periods, without a period
  cap. This is a numerical periodic-window excess statement, not ordinary
  integer realization of W.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:45:00Z
updated: 2026-10-28T03:59:24Z
---

# Exact periodic excess for the increasing-run word

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4988_ramp_periodic_excess/_proof|_proof]]: Every repeated overlap has at most one three; the resulting quadratic expression has its maximum at run 31.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean warrant is asserted. The [proof](_proof.md) establishes only the stated scope.

## Roadmap

The proposition is complete at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/_index|The arithmetic-precision sketch keeps the full P5 count and fixed-source H2 supplier separate from these scoped results]].

**How to verify.** Read the argument and run [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/arithmetic_precision/evidence/_index|the deterministic exact checks at their declared finite scope]].
