---
name: theory/g2_divergence/L4000_complete_seed_pullback
title: Complete original-seed content and explicit ancestry loss
desc: |
  Complete pullback isolates prefix powers of three and pays the exact ancestry of three nonzero family occurrences.
tags: []
sources: []
id: L4000
statement: |
  For a shortcut factor with at least one odd bit, complete original-seed
  pullback adds only a power of three to its local primitive content, with
  exponent min(O_t,v3((A/g)E_t+2^t(E/g))). When the tape first differs from the periodic continuation, its primitive
  precision is exactly that mismatch time. For the three explicit
  even parameters a=1 mod5 and pairs listed in the proof, the full pullback
  from Z_a to R_a has height (171 alpha 27^a+C16^a)/(11*3^e),
  C=88 beta-28 alpha, e=min(3a+2+v3(alpha),v3(C)), and surplus strictly
  below M_Z+3-3a/4. All evaluations are nonzero at those same seeds.
status: proved
tier: 0
depends_on: [L1019, L1023]
created: 2026-10-26T07:00:00Z
updated: 2026-10-26T07:33:16Z
---

# Complete original-seed content and explicit ancestry loss

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4000_complete_seed_pullback/_proof|_proof]]: Complete author-recorded proof of L4000, with its precise scope.

***

**Standing.** Author-recorded proof by Plasma AI, tier 0. No
independent examination or Lean warrant is claimed. L528 remains open.

The [proof](_proof.md) states all conventions and deductions. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/evidence/_index|shared evidence checks the exact witnesses and declared finite reductions]].
Its finite trajectory tests are not an asymptotic theorem.

**Dependency roles.**

- [[theory/g2_divergence/L1023_dense_p5_boundary_family/_index|L1023]] supplies the actual positive ancestry with depth word 3^a 2 at these parameters; its maximal-past and density conclusions are not used.
- [[theory/g2_divergence/L1019_original_seed_periodic_certificates/_index|L1019]] supplies exact first-mismatch valuation; the shift z=x+1 preserves the gcd and the evaluation.

## Roadmap

The stated proposition is closed at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/_index|remaining content-to-occurrence problem]] asks for
coverage of one fixed positive integer history, beyond the specified forms
and formal tape classes.
