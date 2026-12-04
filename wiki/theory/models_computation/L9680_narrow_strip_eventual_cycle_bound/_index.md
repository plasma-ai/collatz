---
name: theory/models_computation/L9680_narrow_strip_eventual_cycle_bound
desc: "A width-5/4 walk has too few factors for an ordinary cycle of period at least 2^262144, using the recorded minimum bound."
tags: []
sources: []
id: L9680
statement: |
  Let an ordinary primitive nonterminal positive 3x+1 cycle have K
  odd steps, exponent word e_0,...,e_(K-1), and minimum m. Cut at its
  minimum and put S_j=j log_2(3)-sum_(i<j)e_i, 0<=j<=K.
  Assume the minimum estimate m<(2^18433/3)K^(17/3), recorded
  as L2921. If max(S_j)-min(S_j)<=5/4, then K<2^262144.
  This conditional result does not independently establish L2921.
  The contradiction for larger K constructs a literal
  nonzero even-sum residual below two with support at most six,
  mass at most 2^A+3^K+7, and height no larger than that mass,
  where A=sum(e_i). No assertion is made for arbitrary-width words
  or for all periods below the displayed threshold.
status: proved
tier: 0
depends_on: [L2921, L9679]
created: 2026-10-29T10:30:00Z
updated: 2026-10-29T10:41:57Z
---

# theory/models_computation/L9680_narrow_strip_eventual_cycle_bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9680_narrow_strip_eventual_cycle_bound/_proof|_proof]]: A width-5/4 walk has too few factors for an ordinary cycle of period at least 2^262144, using the recorded minimum bound.

***

The [proof](_proof.md) states the conventions, argument and limits.

**Area frame.** [[theory/models_computation/_index|The computation chapter frames exact constructions on one complete source]].

## Standing and verification

Author-recorded, tier 0. No independent examination or Lean proof is
claimed. The [[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/evidence/_index|retained replay]] recomputes the
finite witnesses and checks the stated computational scope. The
[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/source_window_selection/affine_bands/_index|affine-band argument]] keeps the ordinary-source
selection gap explicit.

**Dependency roles.** [[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|L2921 supplies the minimum bound at its author-recorded standing]]; [[theory/models_computation/L9679_native_smooth_literal_compiler/_index|L9679 supplies the literal division and unit conversion]].

## Roadmap

The stated result has no remaining obligation at author standing.
Universal exclusion of nonterminal ordinary cycles remains open.
