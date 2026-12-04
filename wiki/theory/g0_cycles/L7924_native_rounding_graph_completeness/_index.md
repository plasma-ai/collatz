---
name: theory/g0_cycles/L7924_native_rounding_graph_completeness
desc: "A source-built whole-phase rounding graph can close without reaching any of nine available native half targets."
tags: []
sources: []
id: L7924
statement: |
  For every positive odd d and primitive positive ordinary 3x+d source
  of odd-value period 2t, with odd t, exponent total 2a, a<2t and
  nonconstant absolute half-height, form the baseline whole-phase graph
  defined in correlated_rounding/whole_phase: the four source means,
  offsets 0, 1/2 and (S_i +/- V_i)/(2S_i), inclusive complete canonical
  clipping, both legal height envelopes, full cyclic projection and
  absorbing ordinary targets, with unrestricted intermediate integers.
  If some positive t-word of total a has D dividing d*rho(v), then
  the reachable baseline graph contains an ordinary target.
status: refuted
tier: 0
depends_on: [L7900, L7914]
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:53:27Z
---

# theory/g0_cycles/L7924_native_rounding_graph_completeness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7924_native_rounding_graph_completeness/_refutation|_refutation]]: A source-built whole-phase rounding graph can close without reaching any of nine available native half targets.

***

The [counterexample](_refutation.md) is an ordinary changed-forcing source
at $d=83066005$, $(t,a)=(9,17)$. Its half cell has nine ordinary words,
but the entire baseline graph has $3163$ states and no target. The unit-source
specialization is not refuted.

**Dependency roles.** [[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900 supplies the full-D target test]];
[[theory/g0_cycles/L7914_complete_canonical_target_envelope/_index|L7914 supplies the complete inclusive canonical box]].
The precise graph is defined in the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/whole_phase|whole-phase construction]].

**Standing.** Author-recorded finite refutation, tier 0. No independent
verification or refutation of the unit supplier is asserted.

**How to verify.** Read the counterexample and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/_index|exact evidence entry point]],
whose quick mode retains this complete counterexample.

## Roadmap

The native completeness statement is refuted. Signed interpolation also
fails on the same source. A common-residue sweep reaches two targets there;
its ordinary unit-source reachability remains open.
