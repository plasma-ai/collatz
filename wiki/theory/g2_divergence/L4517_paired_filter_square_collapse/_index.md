---
name: theory/g2_divergence/L4517_paired_filter_square_collapse
title: "Two successive opening filters leave only periodic tapes"
desc: "The binary constraints for the opening filter and its square have three recurrent simple cycles and no positive ordinary paired realizer."
tags: []
sources: []
id: L4517
statement: |
  Let F=-1-X^2+X^4+X^5+X^6+X^7-X^8 and let S be the
  one-sided shift. If a binary tape e has F(S)e and F(S)^2e binary
  at every index, then e is eventually constant zero, constant one,
  or a shift of the periodic tape 0011. No such e is the digit tape
  of a positive ordinary integer chain 128v_(j+1)=243v_j-9+e_j.
  Consequently this fixed F has no positive ordinary paired domain
  closed under two successive literal applications.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T22:40:00Z
updated: 2026-10-26T22:50:24Z
---

# Two successive opening filters leave only periodic tapes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4517_paired_filter_square_collapse/_proof|_proof]]: The binary constraints for the opening filter and its square have three recurrent simple cycles and no positive ordinary paired realizer.

***

**Standing.** Author-recorded proof, tier 0. No independent review is asserted.

The claim is a finite-computation-supported obstruction for this specific filter. It does not settle adaptive closure or arbitrary H2 coverage.

## How to verify

The [proof](_proof.md) gives the exact argument and its scope. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/evidence/_index|shared evidence]] recomputes the associated finite controls;
it does not establish an ordinary divergent input or the missing source supplier.

## Roadmap

The stated result is complete at author standing. The
[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/_index|whole-target descent sketch]] still requires an ordinary output
with the stated source budget and cofinal depth control for arbitrary H2 input.
