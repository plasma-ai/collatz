---
name: theory/g2_divergence/pole_excursions/L8392_conditional_negative_cycle_bridge
title: "An explicit negative-cycle bridge would contract the original source"
desc: "An explicit negative-cycle bridge would contract the original source."
tags: []
sources: []
id: "L8392"
statement: "Let H and w=N/2^2251 be the explicit fixed suffix and dyadic shadow defined in the proof. If some word V of length 2251 maps one of the eleven native -17 cycle points c to w as an affine word, then every positive ordinary source n realizing the stated B U^q H prefix and the inherited -202 guard, q>=127, has a positive ordinary merging ancestor a0=c+alpha(n+eta)<n with 0<alpha<=3^28/2^126<2^-81 and 0<eta<2^20. Divergence and H2 transfer to a0."
status: "proved"
tier: 0
depends_on: ["L8390"]
created: 2026-10-27T21:49:07Z
updated: 2026-10-28T00:28:46Z
---

# An explicit negative-cycle bridge would contract the original source

[[theory/g2_divergence/pole_excursions/_index|..]]

[[theory/g2_divergence/pole_excursions/L8392_conditional_negative_cycle_bridge/_proof|_proof]]: Exact argument with ordinary guards, controls, and limitations.

***

**Statement.** Let H and w=N/2^2251 be the explicit fixed suffix and dyadic shadow defined in the proof. If some word V of length 2251 maps one of the eleven native -17 cycle points c to w as an affine word, then every positive ordinary source n realizing the stated B U^q H prefix and the inherited -202 guard, q>=127, has a positive ordinary merging ancestor a0=c+alpha(n+eta)<n with 0<alpha<=3^28/2^126<2^-81 and 0<eta<2^20. Divergence and H2 transfer to a0.

**Standing.** Author-recorded proof, tier 0. The conditional hypotheses and finite scopes below are part of the statement. No independent review, Lean warrant, or solution of L528 is claimed.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L8390_merging_ancestor_floors/_index|L8390 supplies the guarded ordinary shortening at the inherited -202 pole]].

**Argument.** [The proof](_proof.md) gives the full deductions. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges/_index|The source-descent sketch explains the remaining acquisition and coverage obligations]].

## Roadmap

The stated result is complete at author standing. The unrestricted source supplier remains open. [[theory/g2_divergence/pole_excursions/L8395_known_cycle_bridge_exclusion/_index|The complete endpoint decision excludes the stated bridge at every word length from these cycles]].

## How to verify

Read the proof and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/ancestor_bridges/evidence/_index|the executable evidence contract]]. The finite checks certify the named witnesses and arithmetic constants; the written arguments carry the all-parameter conclusions.
