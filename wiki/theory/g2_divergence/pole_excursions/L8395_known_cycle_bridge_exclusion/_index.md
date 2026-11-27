---
name: theory/g2_divergence/pole_excursions/L8395_known_cycle_bridge_exclusion
title: "The fixed dyadic bridge has no known-cycle source"
desc: "The fixed dyadic bridge has no known-cycle source."
tags: []
sources: []
id: "L8395"
statement: "For the exact reduced dyadic w=N/2^2251 defined in L8392, no finite binary affine 3x+1 word of any length sends any phase of the native cycles at -1, -5 or -17 to w. The fifteen phases are -1,-5,-7,-10,-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34. The result uses a complete exact 33780-case endpoint decision and a denominator-rigidity reduction; it does not classify other negative cycles or targets."
status: "proved"
tier: 0
depends_on: ["L8392"]
created: "2026-10-28T00:20:00Z"
updated: 2026-10-28T00:28:46Z
---

# The fixed dyadic bridge has no known-cycle source

[[theory/g2_divergence/pole_excursions/_index|..]]

***

**Statement.** For the exact reduced dyadic w=N/2^2251 defined in L8392, no finite binary affine 3x+1 word of any length sends any phase of the native cycles at -1, -5 or -17 to w. The fifteen phases are -1,-5,-7,-10,-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34. The result uses a complete exact 33780-case endpoint decision and a denominator-rigidity reduction; it does not classify other negative cycles or targets.

**Standing.** Author-recorded proof, tier 0. No independent review, Lean
warrant, or proof of L528 is claimed. The finite and formal scopes in the
statement are essential.

**Argument.** [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/contact_accounting|The complete proof is in the section “Complete endpoint decision” and its following deductions]]. The length-2251 carry decoder is exhaustive over every odd count and phase. A preceding native integer prefix merely rotates the cycle phase. This refutes the endpoint hypothesis, not the conditional implication of L8392 or L528.

**Dependency roles.** [[theory/g2_divergence/pole_excursions/L8392_conditional_negative_cycle_bridge/_index|L8392 defines the exact dyadic target; its conditional implication is not assumed to have an example]].

## How to verify

Read the complete argument and [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/evidence/_index|the exact evidence contract]]. The owned main.py reruns the declared arithmetic and finite
certificates. The written reductions carry all-length and all-parameter
quantifiers; successful finite examples alone do not supply those reductions.

## Roadmap

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/source_conditioned_inverses/_index|The source-descent sketch retains the missing actual-source occurrence link]].
