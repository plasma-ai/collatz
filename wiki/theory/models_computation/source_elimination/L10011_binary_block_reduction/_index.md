---
name: theory/models_computation/source_elimination/L10011_binary_block_reduction
desc: "Infinite positive concatenations of two seven-letter shortcut blocks are equivalent to an exact two-residue integer map; finite lifts and periodic exclusions leave the aperiodic case open."
tags: []
sources: []
id: "L10011"
statement: "A positive integer has an infinite native shortcut word in {1101110,1110110}^omega if and only if some positive integer h=106 modulo 115 remains forever in the partial map h->243*(h/128) for h=0 modulo 128, and h->243*((h+1)/128)-1 for h=127 modulo 128. Every finite word of n allowed branches has a positive lift h<115*128^n. No eventually periodic infinite branch word has a positive survivor. If m_n is the least positive h=106 modulo 115 surviving n branches, then exclusion of all positive infinite survivors is equivalent to m_n tending to infinity."
status: "proved"
depends_on: []
tier: 0
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T15:45:36Z
---

# theory/models_computation/source_elimination/L10011_binary_block_reduction

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L10011_binary_block_reduction/_proof|_proof]]: Infinite positive concatenations of two seven-letter shortcut blocks are equivalent to an exact two-residue integer map; finite lifts and periodic exclusions leave the aperiodic case open.

***

A positive integer has an infinite native shortcut word in {1101110,1110110}^omega if and only if some positive integer h=106 modulo 115 remains forever in the partial map h->243*(h/128) for h=0 modulo 128, and h->243*((h+1)/128)-1 for h=127 modulo 128. Every finite word of n allowed branches has a positive lift h<115*128^n. No eventually periodic infinite branch word has a positive survivor. If m_n is the least positive h=106 modulo 115 surviving n branches, then exclusion of all positive infinite survivors is equivalent to m_n tending to infinity.

The reduction and its periodic exclusion are direct algebraic statements about positive integral native paths; no density or 2-adic-to-integer transfer is assumed.

The [proof](_proof.md) is author-recorded, tier 0; it has not received independent adversarial verification.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/_index|The continuation argument]] places this claim in the conditional fixed-original C sketch. [[research/models_computation/recursive_source_guards/changing_centers/continuation/evidence/_index|Its common executable evidence]] checks the stated finite witnesses; it does not establish an open universal premise.

## Roadmap

- [x] Retain the exact scoped argument and its required witnesses.
- [ ] Obtain independent scrutiny before treating this as a settled premise of a candidate solution.
