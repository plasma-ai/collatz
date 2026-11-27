---
name: theory/g2_divergence/pole_excursions/L4631_constant_offset_two_block_closure
title: "Constant-offset closure on two blocks gives an inverse merge"
desc: "The {110,1110} constant-offset contractions reduce to the identity and one unpaid inverse merge."
tags: []
sources: []
id: "L4631"
statement: "Consider the input block language {110,1110}^omega, paired with output blocks 1^(d-k_d)01^k_d of the same length and weight, d in {2,3}, 0<=k_d<=d. Require a constant relation y+1=alpha*(x+1)+gamma at every block boundary, 0<alpha<=1, and closure of the output run lengths in {2,3} for every pair of adjacent input blocks. The only coefficient choices are (alpha,gamma,k_2,k_3)=(1,0,0,0) and (8/9,-4/9,0,1). The second map is y=(8x-5)/9 and T_110(y)=x. Its mod-nine integrality guard is automatic after one completed input block, not asserted at the original initial cut; on a divergent ordinary source starting in this language, entry after a nonempty whole-block prefix has completion cost ratio (8/9)*P_n(t)>=1, so this inverse merge is not a strict originally paid completion descent."
status: "proved"
tier: 0
depends_on: ["L3924"]
created: "2026-10-27T10:50:00Z"
updated: 2026-10-31T21:28:12Z
---

# Constant-offset closure on two blocks gives an inverse merge

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L4631_constant_offset_two_block_closure/_proof|_proof]]: Exact rotation classification, original guard, inverse identity and full prefix price.

***

**Statement.** Consider the input block language {110,1110}^omega, paired with output blocks 1^(d-k_d)01^k_d of the same length and weight, d in {2,3}, 0<=k_d<=d. Require a constant relation y+1=alpha*(x+1)+gamma at every block boundary, 0<alpha<=1, and closure of the output run lengths in {2,3} for every pair of adjacent input blocks. The only coefficient choices are (alpha,gamma,k_2,k_3)=(1,0,0,0) and (8/9,-4/9,0,1). The second map is y=(8x-5)/9 and T_110(y)=x. Its mod-nine integrality guard is automatic after one completed input block, not asserted at the original initial cut; on a divergent ordinary source starting in this language, entry after a nonempty whole-block prefix has completion cost ratio (8/9)*P_n(t)>=1, so this inverse merge is not a strict originally paid completion descent.

**Standing.** Author-recorded proof, tier 0, by Plasma AI. No independent verification or Lean warrant is claimed.

**Dependency roles.** The coefficient classification is elementary and self-contained. [[theory/g1_tower/L3924_uniform_completion_comparison/_index|L3924]] supplies the finite positive completion only for the final divergent-source price comparison.

**Role.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/_index|The source-descent sketch]] retains unbounded centers after this restricted constant-offset repair reduces to an inverse merge. This does not classify all finite banks.

## Roadmap

The restricted classification is complete at author standing. Nonconstant offset banks, arbitrary affine choices and actual-source coverage are outside it.

## How to verify

Read the [argument](_proof.md). [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/resonant_shadows/evidence/_index|The shared exact replay]] checks all twelve rotation pairs, both fixed-offset equations and the stated coefficient list; the proof is algebraic, not a numerical census of slopes.
