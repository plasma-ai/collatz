---
name: theory/models_computation/non_well_founded_loop_exclusion/L5377_critical_stochastic_clock_obstruction
desc: "A scalar accumulator over an irreducible stochastic clock reduces to a finite weighted automaton and cannot supply strict descent."
tags: []
sources: []
id: L5377
statement: |
  In the nonnegative comparison system of L5368, suppose
  F=((1,p0),(0,P)) and T=((1,p1),(0,Q)), where P,Q are
  row-stochastic and P+Q is irreducible. Then both dynamic
  comparison rows vanish. This excludes a scalar accumulator
  coupled to an arbitrary finite stochastic critical clock,
  including a clock with nonconstant canonical states.
status: proved
tier: 0
depends_on:
  - L5355
  - L5368
  - L5375
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5377_critical_stochastic_clock_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5377_critical_stochastic_clock_obstruction/_proof|_proof]]: Critical rate matching forces exact clock semantics; bounded rational regular coordinates give a finite automaton for the accumulator.

***

The [proof](_proof.md) treats a critical remainder whose coordinates
stay uniformly positive. The original ternary comparisons force exact
clock semantics. Simultaneous regularity then makes the reachable
clock states finite, and the accumulator has a deterministic weighted
automaton representation.

## Standing and dependencies

Author-recorded, tier 0. The final contradiction invokes the
author-level [[theory/models_computation/non_well_founded_loop_exclusion/L5355_signed_arctic_uniform_drop_obstruction/_index|finite max-plus uniform-drop obstruction L5355]].
This reduction does not independently verify that separate proof.
It also uses the published simultaneous-base rationality theorem
through [[theory/models_computation/non_well_founded_loop_exclusion/L5368_contracting_remainder_obstruction/_index|L5368]].
There is no computational premise, independent review, or Lean proof.

More general coupled critical components need not have a scalar
accumulator or a positive common fixed clock column. They remain
outside this statement. No strict loop certificate or cycle theorem
is obtained here.

## Roadmap

The stated reduction of scalar accumulators over irreducible stochastic clocks to finite weighted automata is closed at author standing (tier 0; no independent review or Lean formalization). Treating coupled critical components without a scalar accumulator or a positive common fixed clock column remains open.
