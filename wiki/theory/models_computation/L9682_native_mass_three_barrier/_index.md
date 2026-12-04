---
name: theory/models_computation/L9682_native_mass_three_barrier
desc: "A complete source has exact minimum successful predivision mass four and a two-fibre excess of exactly two."
tags: []
sources: []
id: L9682
statement: |
  For the complete word at guarded_transfer/evidence/assets/near_critical_word.json,
  K=15601, A=24727, retain its original D and all 24646 native
  coordinates a. For every integer coefficient vector c with
  0<sum|c_i|<=3 and F=c.a nonzero, T(F)=|DF|/(D 2^v2(DF)3^v3(DF))
  is at least one, and equality is attained by 2q_159-x_159=1.
  The mass-four form x_161+q_181-x_159-x_167 has binary/ternary
  levels 1/7 and T(F)<1. Hence four is the least successful original
  coefficient mass in this normalized family on this fixed source.
  For the 128 smallest native coordinates, the unordered pair-sum
  atoms with repetition have 8256 elements and 8245 distinct original
  numerators. At M=2*3^7, their ordered near-band mass C_M is 8280
  and exact-zero mass Z is 8278, as defined in the proof. The unique
  unordered nonzero near-band pair yields that mass-four form.
  Its even literal compiler has mass 2134736, height 1542117 and
  support fourteen. No universal mass-four bound or minimum literal
  coefficient mass is asserted.
status: proved
tier: 0
depends_on: [L9679]
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:41:57Z
---

# theory/models_computation/L9682_native_mass_three_barrier

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9682_native_mass_three_barrier/_proof|_proof]]: A complete source has exact minimum successful predivision mass four and a two-fibre excess of exactly two.

***

The [proof](_proof.md) states the conventions, argument and limits.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames exact constructions on one complete source]].

## Standing and verification

Author-recorded, tier 0. No independent examination or Lean proof is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/evidence/_index|retained replay]] recomputes the
finite witnesses and checks the stated computational scope. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/_index|affine-band argument]] keeps the ordinary-source
selection gap explicit.

**Dependency roles.** [[theory/models_computation/L9679_native_smooth_literal_compiler/_index|L9679 supplies the literal division and unit conversion]].

## Roadmap

The stated result has no remaining obligation at author standing.
Universal exclusion of nonterminal ordinary cycles remains open.
