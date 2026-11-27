---
name: theory/models_computation/non_well_founded_loop_exclusion/L5379_exact_carry_measure_rigidity
desc: "Exact mixed-base carries with an irreducible binary aggregate have one scalar weight for every mixed cylinder."
tags: []
sources:
  - "D. J. Rudolph, x2 and x3 invariant measures and entropy, ETDS 10 (1990), 395-406."
id: L5379
statement: |
  Let F,T,A,B,C be finite square nonnegative real matrices satisfying
  AF=FA, BF=TA, CF=FB, AT=TB, BT=FC and CT=TC. Suppose F,T
  have positive row sums, S=F+T is irreducible, and V=A+B+C
  is nonzero. Let rho be the Perron root of S and choose positive
  Perron vectors l,v with lv=1. Then Vv=eta v and lV=eta l
  for some eta>0. Every mixed product M_w with p binary letters
  and q ternary letters satisfies l M_w v=(rho/2)^p(eta/3)^q.
  In particular, after diagonal conjugation by diag(v) and division
  of each binary letter by rho/2, all binary products have uniformly
  bounded row sums and spectral radius one.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T10:50:33Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5379_exact_carry_measure_rigidity

[[theory/models_computation/non_well_founded_loop_exclusion/_index|..]]

[[theory/models_computation/non_well_founded_loop_exclusion/L5379_exact_carry_measure_rigidity/_proof|_proof]]: Row-valued subdivision, a positive-entropy label measure, and published rigidity determine every mixed-cylinder weight.

***

The [proof](_proof.md) constructs a row of measures whose binary and
ternary subdivision operators commute. The binary label process is
ergodic with positive entropy. The published
[[../library/rudolph_1990_x2_x3_invariant_measures/theorem_4_9|Rudolph circle theorem supplies Lebesgue rigidity]];
mixed-cylinder weights then give the formula in the statement.

## Standing and scope

Author-recorded, tier 0. The carry-to-measure interface, including
matrix order, entropy and coding endpoints, requires focused review
before substantial reliance. The published theorem is an imported
premise; no new proof of it, independent verdict on this interface,
or Lean proof is claimed. There is no computational premise.

The conclusion is a representation constraint, not a cycle theorem.
Neither well-foundedness nor an entrywise positive product is used.
Individual ternary letters may have zero rows: only V must be nonzero.

## Roadmap

The author argument is complete at the stated scope. Its use for
strictness is explained in the
[[research/models_computation/non_well_founded_loop_exclusion/reducible_couplings|coupled-certificate sketch]],
whose general reducible construction remains open.
