---
name: theory/g2_divergence/L10299_pair_coherence_lifetime
title: "Exact parity coherence lifetime of an integer pair"
desc: "The valuation of a nonzero displacement counts precisely how many native resets preserve endpoint parity agreement."
tags: []
sources: []
id: L10299
statement: |
  Let T_(a,c)(x)=x/2 for even x and (ax+c)/2 for odd x, with a>=3 odd
  and c in {-1,1}. If integers x<y satisfy y-x=2^k m, k>=0 an integer and m odd, then
  T^j(x) and T^j(y) have equal parity for 0<=j<k and different parity at
  j=k, and T^k(y)-T^k(x)=a^o m, where o counts odd iterates of x before k.
  For the positive shortcut 3x+1 map, v2(x+1) equals the initial run length
  of odd iterates. In an injective integer orbit, a lag pair's coherence
  lifetime is therefore v2 of the absolute displacement, equivalently the
  agreement length of the two corresponding parity tails.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T22:53:06Z
updated: 2026-10-28T22:58:25Z
---

# Exact parity coherence lifetime of an integer pair

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L10299_pair_coherence_lifetime/_proof|_proof]]: The valuation of a nonzero displacement counts precisely how many native resets preserve endpoint parity agreement.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
formal verification is asserted.

Read the [argument](_proof.md) for the complete statement, proof and limits.

## How to verify

Read the argument and run the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/evidence/_index|shared evidence]].
The finite tests supplement the proof; they do not establish an infinite
original-source mass bound.

## Roadmap

The stated result is complete at author scope. Its role and the remaining
quantitative gap are in the [[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/hardy_multiplier/mixed_correlation/phase_bank/source_budget/signed_tail/conditional_products/carry_residue/source_corrections/endpoint_curvature/mixed_roots/signed_transport/joint_schur/_index|joint Schur sketch]].
Neither L528 nor any of the three full ordinary infinite block exclusions
is proved here.
