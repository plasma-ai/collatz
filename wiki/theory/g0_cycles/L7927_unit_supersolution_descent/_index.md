---
name: theory/g0_cycles/L7927_unit_supersolution_descent
desc: "An ordinary positive unit supersolution can be componentwise minimal in the full canonical box without being literal."
tags: []
sources: []
id: L7927
statement: |
  For every positive alpha with D=2^sum(alpha)-3^len(alpha)>0,
  let C be the complete canonical target envelope. If a positive integer
  canonical row B in [1,C] has legal physical exponents and
  2^alpha_i B_(i+1)-3B_i>=low(B_i) at every phase but is not literal,
  then there is a different positive integer canonical row B'<=B
  componentwise, with legal physical exponents and the same inequalities.
status: refuted
tier: 0
depends_on: [L7914]
created: 2026-10-28T07:38:31Z
updated: 2026-10-28T07:53:27Z
---

# theory/g0_cycles/L7927_unit_supersolution_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7927_unit_supersolution_descent/_refutation|_refutation]]: An ordinary positive unit supersolution can be componentwise minimal in the full canonical box without being literal.

***

For $\alpha=(2,1,2)$ the row $(9,7,11)$ is a counterexample.
The [refutation](_refutation.md) checks the full finite box, not just its
nearest-integer neighborhood. This refutes a source-free unit descent
principle, not the implication from a joint ordinary unit source.

**Dependency roles.** [[theory/g0_cycles/L7914_complete_canonical_target_envelope/_index|L7914 gives the complete box $(12,9,15)$]].

**Standing.** Author-recorded finite refutation, tier 0. No independent
verification is asserted.

**How to verify.** Read the refutation and run the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/evidence/_index|complete unit-box check]].

## Roadmap

The descent principle is false. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/correlated_rounding/unit_rounding|cyclic matrix and adjacent-strip consumers]]
retain stronger compatibility hypotheses; their joint-source supplier remains
open.
