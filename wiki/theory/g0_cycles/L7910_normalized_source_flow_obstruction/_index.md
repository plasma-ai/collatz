---
name: theory/g0_cycles/L7910_normalized_source_flow_obstruction
desc: "A primitive two-traversal source supports a fractional vertex after one-unit-per-phase normalization, blocking source-face rounding."
tags: []
sources: []
id: L7910
statement: |
  Let a deterministic finite directed graph have phases modulo t,
  every edge advancing the phase by one, and a simple directed cycle
  of length 2t, visiting each phase twice.
  In its polytope of nonnegative conserved edge flows with total one
  through each phase, the flow assigning weight 1/2 to every cycle
  edge and zero to every other edge is a fractional vertex. The face
  supported on that cycle contains no integral normalized flow.
  The 2t-1 consecutive cycle conservation rows together with the
  phase-zero normalization have a square minor of absolute determinant
  2. In particular, a primitive ordinary coupled 3x+1 source of odd
  period 2t gives this obstruction in its finite graph 0<R_i<S_i;
  no literal t-periodic row can use only its source support.
status: proved
tier: 0
depends_on: [L2100]
created: 2026-10-27T14:39:01Z
updated: 2026-10-27T14:53:49Z
---

# theory/g0_cycles/L7910_normalized_source_flow_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7910_normalized_source_flow_obstruction/_proof|_proof]]: A primitive two-traversal source supports a fractional vertex after one-unit-per-phase normalization, blocking source-face rounding.

***

The [proof](_proof.md) applies to a deterministic phase graph and then
to the actual ordinary source rows. It is conditional on the source;
it does not assume that a nontrivial positive unit source exists.

**Dependency roles.** [[theory/g0_cycles/L2100_coupled_height_decomposition/_index|L2100 supplies the two exchanged ordinary rows]]
for the coupled-source specialization. The graph argument is elementary.

**Standing.** Author-recorded proof, tier 0. The obstruction concerns
rounding within the source support and generic integrality of the
normalized circulation polytope. It proves neither source exclusion
nor the failure of arbitrary nonlinear rectification.

**How to verify.** Read the proof. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|carry-flow evidence]] checks the displayed matrix
construction at several lengths as a calibration of the general argument.

## Roadmap

The restricted obstruction is proved. A construction may introduce
other rows and another cycle component. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/carry_rounding|finite edit construction]] does this on inhabited
changed-forcing controls, but its ordinary unit nonemptiness remains open.
