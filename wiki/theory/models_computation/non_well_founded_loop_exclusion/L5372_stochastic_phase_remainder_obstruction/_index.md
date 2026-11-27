---
name: theory/models_computation/non_well_founded_loop_exclusion/L5372_stochastic_phase_remainder_obstruction
desc: "A stochastic phase with an irreducible even letter cannot observe a subcritical remainder in the nonnegative certificate system."
tags: []
sources: []
id: L5372
statement: |
  In the nonnegative matrix comparison system of L5368, suppose
  F=((P,p0),(0,U0)), T=((Q,p1),(0,U1)), where P,Q are row-stochastic,
  P is irreducible, rho(U0)<1, and rho(U0+U1)<2. Then p0=p1=0 and both dynamic
  comparison rows vanish. Thus this class supplies no strict parity,
  in any phase or remainder dimension.
status: proved
tier: 0
depends_on:
  - L5368
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T08:30:16Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5372_stochastic_phase_remainder_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5372_stochastic_phase_remainder_obstruction/_proof|_proof]]: A uniformly integrable martingale and fixed-suffix comparisons force a constant boundary potential and exact observable carries.

***

The [proof](_proof.md) replaces a scalar accumulator by a stochastic
phase. It permits different stationary rows, periodicity, and the
absence of any positive binary product. A uniformly integrable
martingale identifies the output limit without asserting consensus
of all phase coordinates. The full binary matrices remain reducible.

## Standing and verification

Author-recorded, tier 0. The proof uses a boundary limit in L1,
exactness forced by an observable Perron row, and the simultaneous-base
argument in [[theory/models_computation/non_well_founded_loop_exclusion/L5368_contracting_remainder_obstruction/_index|L5368]].
The random digits in the proof are an averaging device over finite
canonical integer numerals. They are not a premise about a Collatz orbit.
There is no computational premise and no independent review or Lean proof.

## Roadmap

The remaining coupled construction must leave at least one of these
hypotheses. A reducible even phase letter is not covered, nor is a
remainder whose mean binary rate is at least two.
