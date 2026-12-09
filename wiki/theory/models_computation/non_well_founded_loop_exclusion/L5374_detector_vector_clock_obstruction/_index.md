---
name: theory/models_computation/non_well_founded_loop_exclusion/L5374_detector_vector_clock_obstruction
desc: "A power-of-two detector cannot observe any vector remainder whose even matrix and binary mean contract."
tags: []
sources: []
id: L5374
statement: |
  In the nonnegative comparison system of L5368, suppose
  F=((1,0,b),(0,1,c),(0,0,U0)),
  T=((0,d,e),(0,1,h),(0,0,U1)), and r=(1,u,v), where d>0,
  rho(U0)<1, and rho(U0+U1)<2. All displayed scalar, row, and
  matrix entries are nonnegative and a>0. Then b=c=e=h=v=0
  and both dynamic comparison rows vanish. Thus this detector
  with an arbitrary finite vector remainder supplies no strict parity.
status: proved
tier: 0
depends_on:
  - L5368
  - L5373
created: 2026-10-27T00:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5374_detector_vector_clock_obstruction

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5374_detector_vector_clock_obstruction/_proof|_proof]]: The middle boundary limit forces exact observable carries, and contracting inverse orbits eliminate the remaining detector coupling.

***

The [proof](_proof.md) first uses the ternary inequalities to remove
the middle accumulator's coupling. Exact inverse integer trajectories
then remove every remaining observed clock contribution. Some binary
products of the remainder may expand.

## Standing and scope

Author-recorded, tier 0. The proof has no computational premise and
has not received independent review. It uses the simultaneous-base
argument of [[theory/models_computation/non_well_founded_loop_exclusion/L5368_contracting_remainder_obstruction/_index|L5368]]
and the explicit integer construction of
[[theory/models_computation/non_well_founded_loop_exclusion/L5373_contracting_inverse_periods/_index|L5373]].
The conclusion excludes this certificate class; it does not settle
the Collatz cycle question.

## Roadmap

The stated power-of-two detector obstruction for mean-contracting vector remainders is closed at author standing (tier 0; no independent review or Lean formalization). Classifying critical or expanding-mean vector-clock detectors remains open.
