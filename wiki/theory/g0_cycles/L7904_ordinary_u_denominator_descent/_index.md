---
name: theory/g0_cycles/L7904_ordinary_u_denominator_descent
desc: "Ordinary U, full M-integrality and a positive rational unit source do not force a half target at its denominator forcing."
tags: []
sources: []
id: L7904
statement: |
  Every positive rational literal 3x+1 cycle of primitive odd
  period 2t, with t odd, exponent total 2a, D=2^a-3^t>0,
  a<2t, minimum greater than 1, and nonconstant absolute half-height,
  whose values all have the same reduced odd denominator d and whose
  coupled U coordinates are ordinary integers, admits a positive
  ordinary 3x+d cycle represented by a positive t-word of total a.
status: refuted
tier: 0
depends_on: [L2100]
created: 2026-10-27T12:05:14Z
updated: 2026-10-27T12:05:14Z
---

# theory/g0_cycles/L7904_ordinary_u_denominator_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7904_ordinary_u_denominator_descent/_refutation|_refutation]]: Two exact ordinary-U rational sources and a complete finite minimum reduction disprove denominator-only half descent.

***

The [refutation](_refutation.md) gives two exact sources, with
denominators 125 and 251. Their denominators are supported entirely
on D, while U is ordinary at every phase. Their same-forcing half
cells are empty by a complete finite minimum calculation.

**Dependency roles.** [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100 defines the coupled coordinates]]
used to state which mode is ordinary.

**Standing.** Author-recorded refutation, tier 0, with exact
computational evidence. It refutes the displayed relaxation of
[[theory/g0_cycles/L7902_ordinary_unit_rectification_supplier/_index|L7902]],
whose source is ordinary in both modes. It is not a counterexample
to L7902.

**How to verify.** Run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|joint-source evidence]].
The source words are retained as exact inputs, and the half-cell
exclusions are recomputed without a trajectory cutoff.

## Roadmap

The stated denominator descent is refuted. A proposed replacement
must retain the missing ordinary S information from the same source;
the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/finite_correction|joint correction construction]]
does so at input, but does not yet prove nonemptiness.
