---
name: theory/g2_divergence/L8783_mixed_shadow_exponent_cover
title: "A certified mixed cover of shadow exponent classes"
desc: "A finite family of checked mixed paths pays the original core on specified shadow exponent classes."
tags: []
sources: []
id: L8783
statement: |
  The 318 guards and paths retained in the linked coverage evidence
  are valid L8782 certificates. Of these, 317 distinct classes
  B=2 modulo 9 modulo 3^8 are covered with binary demand M<=25;
  173 use forward edges, and all their leading core coefficients are
  at most 3456. Hence 317 specified odd classes of N modulo 1458
  have original-core descent for n=8^N-5 whenever N>=9 is odd.
  The remaining certificate covers B=2 modulo 3^12 with M>=7 and
  adds N=1 modulo 118098 for N>=118099. All outputs join the original
  source at their retained clocks. Uncovered classes are not excluded.
status: proved
tier: 0
depends_on: ["L8782"]
created: 2026-10-28T04:07:56Z
updated: 2026-10-28T04:20:01Z
---

# A certified mixed cover of shadow exponent classes

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L8783_mixed_shadow_exponent_cover/_proof|_proof]]: Author-recorded argument with literal integer scope, dependency roles and controls.

***

**Standing.** Author-recorded by Plasma AI, tier 0. The argument and
exact checks have no independent review or formal verification. This is
not a proof of L528.

## How to verify

Read the [argument](_proof.md). The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/evidence/_index|shared local evidence]]
checks the finite witnesses and algebra at its stated scope; the quantified
conclusions use the written argument.

## Roadmap

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/orbit_filter_descent/spine_contours/coverage/_index|original-source coverage sketch]] states how this
result constrains the proposed descent and preserves the unresolved
minimum-conditioned supplier. No further obligation is claimed for this
statement beyond its author-recorded verification standing.
