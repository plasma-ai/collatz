---
name: theory/models_computation/pair_trace/L10702_phase_modulus_boundary_obstruction
desc: "Large ternary resonances and reflected minus-map phases obstruct a supplier based only on Fourier magnitudes."
tags: []
sources: []
id: L10702
statement: |
  For the normalized plus-root moments M_n(k) of L10697,
  3^80<2^128 and Re M_128(3^80)>2/3.
  For the canonical shortcut 3x-1 law rooted at (1,3), the phase law
  is the reflection t->1-t of the plus law rooted at (2,3), with the same
  weights, so all corresponding Fourier magnitudes agree.
  The all-odd phases are respectively 1/3^(n+1) and 1-1/3^(n+1).
  At physical cutoff z=2 and n>=1 the minus atom is included and the plus
  atom excluded. The minus 5,7,10 cycle gives an unbounded density atom.
status: proved
tier: 0
depends_on: [L10697]
created: 2026-10-28T19:10:00Z
updated: 2026-10-28T19:22:03Z
---

# theory/models_computation/pair_trace/L10702_phase_modulus_boundary_obstruction

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L10702_phase_modulus_boundary_obstruction/_proof|_proof]]: Large ternary resonances and reflected minus-map phases obstruct a supplier based only on Fourier magnitudes.

***

The [proof](_proof.md) gives the complete argument.

[[theory/models_computation/pair_trace/L10697_anchored_character_cascade/_index|L10697 supplies the exact phase moments and arithmetic masks used to locate these obstructions]].

## Standing and verification

Author-recorded, tier 0. No independent review or Lean verification is asserted. [[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/evidence/_index|The exact evidence record]] states the checked domains, arithmetic and limitations.

## Roadmap

[[research/spine_potential/fixed_source_phase_discrepancy/harmonic_variation/ordered_transport/pair_energy/phase_density/_index|The consuming argument]] retains the fixed original source and identifies the remaining signed estimate. This claim does not settle L529.
