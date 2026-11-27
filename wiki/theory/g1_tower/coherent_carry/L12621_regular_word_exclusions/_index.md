---
name: theory/g1_tower/coherent_carry/L12621_regular_word_exclusions
desc: Repeated-defect source-height bounds exclude two regular H1 test words from positive integer parity itineraries.
tags: []
sources: []
id: L12621
statement: |
  Neither w_*=product_{j>=1}1^bitlength(j)0 nor the word formed,
  for successive d>=1, by 2^(d-1) repetitions of
  1^d(10)^ceil(3d/5) is the infinite shortcut-3x+1 parity word
  of any positive integer source.
status: proved
tier: 0
depends_on: [L8174]
created: 2026-10-29T21:24:49Z
updated: 2026-10-29T21:40:10Z
---

# theory/g1_tower/coherent_carry/L12621_regular_word_exclusions

[[theory/g1_tower/coherent_carry/_index|..]]

[[theory/g1_tower/coherent_carry/L12621_regular_word_exclusions/_proof|_proof]]: Repeated-defect source-height bounds exclude two regular H1 test words from positive integer parity itineraries.

***

**Standing.** Author-recorded proof, tier 0. No independent review is recorded.

**Dependency role.** [[theory/models_computation/growing_burst_arithmetic/L8174_repeated_word_conductor_charge/_index|L8174 supplies the repeated-word divisibility charge]], rederived in the proof. The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/periodic_defects|periodic-defect analysis]] explains why this genuine source-height exclusion does not extend to arbitrary changing words.

The [proof](_proof.md) supplies the mathematical warrant.
The [[research/spine_potential/g1_tower_kill_l527/coherent_carry/evidence/_index|shared evidence entry point]] reconstructs the finite fixtures; it does not establish an infinite conclusion from samples.

## Roadmap

The stated result is complete. The [[theory/g1_tower/coherent_carry/L12613_original_height_odd_bill/_index|cumulative original-height bill]] remains open.
