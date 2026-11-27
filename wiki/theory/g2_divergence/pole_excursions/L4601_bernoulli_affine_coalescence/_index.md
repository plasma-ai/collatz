---
name: theory/g2_divergence/pole_excursions/L4601_bernoulli_affine_coalescence
title: "Bernoulli rational-affine companions coalesce or have unbounded discrepancy"
desc: "Bernoulli rational-affine companions coalesce or have unbounded discrepancy."
tags: []
sources: []
id: L4601
statement: |
  Let x in Z_2 have iid Bernoulli(rho) shortcut parity bits, 0<rho<1.
  Almost surely, simultaneously for every rational affine map phi(x)=a*x+b
  with a nonzero and phi(x) in Z_2, bounded synchronous odd-count discrepancy
  between the orbits of x and phi(x) implies eventual coalescence with a fixed
  integer time shift. If rho>1/2, almost surely each such pair either coalesces
  with a fixed shift or its output-minus-input odd-count discrepancy tends to
  minus infinity; if rho<1/2 replace minus infinity by plus infinity.
  This is an almost-sure statement, not an exclusion for specified ordinary
  positive integers.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T21:36:42Z
updated: 2026-10-26T21:38:53Z
---

# Bernoulli rational-affine companions coalesce or have unbounded discrepancy

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4601_bernoulli_affine_coalescence/_proof|_proof]]: Exact proof, controls and limitations of L4601.

***

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent
review or Lean warrant is claimed. The frontmatter is the exact statement;
the [argument](_proof.md) supplies its proof and scope.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/_index|The original-source excursion sketch]]
explains the implication toward L528 and the remaining actual-source gap.
This result does not settle L528.

## Roadmap

The stated proposition is complete at author standing. The linked sketch
keeps the occurrence and source-payment obligations separate.

## How to verify

Read the mathematical argument. The probabilistic conclusion has no
computational proof; finite word tests would not establish its almost-sure quantifier.
