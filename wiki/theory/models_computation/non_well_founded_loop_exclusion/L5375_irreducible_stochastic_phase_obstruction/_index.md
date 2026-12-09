---
name: theory/models_computation/non_well_founded_loop_exclusion/L5375_irreducible_stochastic_phase_obstruction
desc: "A jointly irreducible stochastic phase cannot observe a subcritical remainder, even when both binary phase letters are reducible."
tags: []
sources: []
id: L5375
statement: |
  In the nonnegative comparison system of L5368, suppose
  F=((P,p0),(0,U0)) and T=((Q,p1),(0,U1)), where P,Q are
  row-stochastic, P+Q is irreducible, rho(U0)<1, and
  rho(U0+U1)<2. Then p0=p1=0 and both dynamic comparison
  rows vanish. No irreducibility of either individual binary
  letter is required. The phase and remainder dimensions are arbitrary.
status: proved
tier: 0
depends_on:
  - L5368
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5375_irreducible_stochastic_phase_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5375_irreducible_stochastic_phase_obstruction/_proof|_proof]]: Unit-offset averaging bounds the ternary phase rate, and ternary superharmonicity forces exact observable semantics.

***

The [proof](_proof.md) bounds the ternary phase rate by an exact
identity over all unit offsets modulo a power of three. The binary
Perron martingale then has a ternary average inequality, which makes
its boundary limit constant without identifying it with the observed
output. This covers phases with two reducible binary letters.

## Standing and scope

Author-recorded, tier 0. There is no computational premise or independent
review. The proof uses the simultaneous-base argument of
[[theory/models_computation/non_well_founded_loop_exclusion/L5368_contracting_remainder_obstruction/_index|L5368]],
including its published Mahler-function theorem. It does not use a
measure-rigidity or reset theorem for matrix semigroups.

A positive common fixed phase column can be changed to the all-ones
column by a diagonal rescaling, giving the same conclusion. A reducible
aggregate phase, a critical or larger mean remainder, or a phase
without that common fixed column is outside the statement. The
existence of a strict certificate in those classes remains open here.

## Roadmap

The stated jointly irreducible stochastic-phase obstruction is closed at author standing (tier 0; no independent review or Lean formalization). Resolving reducible aggregate phases, critical or expanding mean remainders, and phases without a positive common fixed column remains open.
