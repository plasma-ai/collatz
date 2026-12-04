---
name: theory/models_computation/source_elimination/L10012_binary_block_exclusion
desc: "GE_bin: exclude a positive integer that remains forever in the two-residue binary-block map; an all-depth least-lift bound is missing."
tags: []
sources: []
id: "L10012"
statement: "No positive integer h congruent to 106 modulo 115 remains forever in the partial map h->243*(h/128) when h=0 modulo 128, and h->243*((h+1)/128)-1 when h=127 modulo 128. Equivalently, no positive integer has native shortcut itinerary in {1101110,1110110}^omega."
status: "open"
depends_on: ["L10011"]
created: "2026-10-28T15:30:00Z"
updated: 2026-10-28T15:45:36Z
---

# theory/models_computation/source_elimination/L10012_binary_block_exclusion

[[theory/models_computation/source_elimination/_index|..]]

***

No positive integer h congruent to 106 modulo 115 remains forever in the partial map h->243*(h/128) when h=0 modulo 128, and h->243*((h+1)/128)-1 when h=127 modulo 128. Equivalently, no positive integer has native shortcut itinerary in {1101110,1110110}^omega.

[[theory/models_computation/source_elimination/L10011_binary_block_reduction/_index|L10011 proves the equivalence, positive finite lifts, and exclusion of eventually periodic branch words]]. The unresolved case is aperiodic. A sufficient next target is m_n>=2^n for the least positive n-block lift, but only depths 4, 8 and 12 have been checked. A uniform lower bound tending to infinity, not a count of residues or a fresh lift at each depth, is needed. This obligation is named GE_bin in the conditional C argument; it is not supplied by the relative-bank consumer or labeled a confirmed weaker keystone.

**Research role.** [[research/models_computation/recursive_source_guards/changing_centers/continuation/_index|The continuation argument]] places this claim in the conditional fixed-original C sketch. [[research/models_computation/recursive_source_guards/changing_centers/continuation/evidence/_index|Its common executable evidence]] checks the stated finite witnesses; it does not establish an open universal premise.

## Roadmap

- [ ] Prove or refute the stated pointwise exclusion.
- [ ] Obtain independent scrutiny before treating this as a settled premise of a candidate solution.
