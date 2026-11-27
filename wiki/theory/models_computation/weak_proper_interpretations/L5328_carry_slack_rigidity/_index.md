---
name: theory/models_computation/weak_proper_interpretations/L5328_carry_slack_rigidity
desc: "The sum of nonnegative carry slacks is a commutator and vanishes under positive left and right Perron vectors."
tags: []
sources: []
id: L5328
statement: |
  For nonnegative matrices F,T,B0,B1,B2 satisfying the six carry inequalities of L5327, set M=F+T and S=B0+B1+B2. Their six right-minus-left slacks sum to M*S-S*M. If M has strictly positive left and right eigenvectors for the same eigenvalue, all six slacks vanish. In particular this holds when M is irreducible. The analogous slack sum for every odd multiplier a is [F+T,sum_{c=0}^{a-1} B_c].
status: proved
tier: 0
depends_on: [L5327]
created: 2026-10-26T21:45:00Z
updated: 2026-10-26T21:56:18Z
---

# theory/models_computation/weak_proper_interpretations/L5328_carry_slack_rigidity

[[theory/models_computation/weak_proper_interpretations/_index|..]]

***

## Proof

The six comparisons are those of [[theory/models_computation/weak_proper_interpretations/L5327_carry_comparison_criterion/_index|the carry-comparison criterion]].
Adding their right sides gives (F+T)(B_0+B_1+B_2); adding their left
sides gives the reverse product. If lM=rho*l and Mr=rho*r with l,r
strictly positive, then

    l(MS-SM)r=0.

Every entry of MS-SM is nonnegative and has a strictly positive
coefficient in this scalar sum. All entries vanish, and therefore every
nonnegative summand slack vanishes. An irreducible nonnegative M has
the required Perron vectors.

For odd a, the map

    (x,c) -> (floor((a*x+c)/2), (a*x+c) mod 2)

bijects {0,1} times {0,...,a-1} with itself: a*x+c runs once through
0,...,2a-1. This proves the general commutator identity.

## Boundary of the conclusion

For M=diag(2,1) and S=((0,1),(0,0)), the commutator MS-SM equals S
and is strictly nonzero and nonnegative. Thus reducibility cannot simply
be discarded. Equality of the six carries also does not force F and T
to commute; [[theory/models_computation/weak_proper_interpretations/L5332_no_core_carry_counterexample/_index|an exact positive tensor example]] exhibits that
stronger conclusion's failure. The identity applies to control maps as
well, without asserting their divergence.


## Standing and verification

Author-recorded, tier 0. No independent whole-statement verification is claimed.
The proof is given here; no numerical search is a premise.

## Roadmap

The stated result has no remaining gap. The construction needed for the
[[research/models_computation/weak_proper_interpretations/_index|whole boundedness sketch]] remains open.
