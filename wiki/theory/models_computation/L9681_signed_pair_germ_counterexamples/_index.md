---
name: theory/models_computation/L9681_signed_pair_germ_counterexamples
desc: "Two complete source words defeat fixed-radius integer germs and every smooth signed native pair; nonlocal odd triples give literal repairs."
tags: []
sources: []
id: L9681
statement: |
  The two complete words in affine_bands/evidence/assets/minimum_germs.json,
  with anchors 179711 and 239387, are primitive positive 3x+1 words
  with K=15601, A=24727 and true minimum at position zero. Their
  full native lists have respectively 22079 and 22119 coordinates.
  Each exact Sigma interval J defined in the proof contains its anchor,
  whose actual source affine maps at offsets -24,...,24 yield distinct
  positive odd integers no smaller than the anchor. For every nonzero
  signed native pair F=a_i-a_j or a_i+a_j, repeated indices allowed,
  T(F)=|DF|/(D 2^v2(DF)3^v3(DF))>=1. Nevertheless the odd forms
  (x_5+x_61-q_55)/3^12 and (x_60+x_41-x_66)/27 respectively
  have absolute affine endpoint bounds on J below 849154/10^6 and
  231652/10^6. Their even literal compilers have mass/height/support
  25883309058944/15088946634348/8 and 108/36/8. Thus the specified
  fixed-germ locally certified cover augmented by all smooth signed
  native pairs fails on positive rational sources, while both words
  have nonlocal literal repairs. This does not refute an ordinary
  cycle supplier or a growing-window construction.
status: proved
tier: 0
depends_on: [L9679]
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:41:57Z
---

# theory/models_computation/L9681_signed_pair_germ_counterexamples

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9681_signed_pair_germ_counterexamples/_proof|_proof]]: Two complete source words defeat fixed-radius integer germs and every smooth signed native pair; nonlocal odd triples give literal repairs.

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
