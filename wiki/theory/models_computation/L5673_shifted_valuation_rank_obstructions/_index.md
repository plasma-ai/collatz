---
name: theory/models_computation/L5673_shifted_valuation_rank_obstructions
desc: "Exact positive-conductor flow balances obstruct three strict shifted-prime-valuation rank families."
tags: []
sources: []
id: L5673
statement: |
  For each S in {{0},{0,1},{0,2}}, no function
  F(n)=sum_(a in S) sum_(prime p) c_(a,p) v_p(n+a), with arbitrary
  real coefficients, strictly decreases on every odd 3x+1 edge
  n->C(n), C(n)=(3n+1)/2^v2(3n+1), with n>1 and 3 not dividing n. This already fails with all
  inputs and outputs below H=162,486,1458 respectively. Exact positive
  integer transition weights, on 5,19,71 distinct transitions respectively,
  cancel every shifted prime valuation. Their total multiplicities K and
  exponent sums A are respectively (5,8),(20,32),(5493,8743), all with
  2^A>3^K. The weighted input and output coordinate multisets differ,
  so these balances are not integer cycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:49:43Z
---

# theory/models_computation/L5673_shifted_valuation_rank_obstructions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5673_shifted_valuation_rank_obstructions/_proof|_proof]]: Exact positive-conductor flow balances obstruct three strict shifted-prime-valuation rank families.

[[theory/models_computation/L5673_shifted_valuation_rank_obstructions/evidence/_index|evidence/]]: Exact reproducible checks for L5673.

***

The [proof](_proof.md) establishes the stated result. The
[exact checks](evidence/_index.md) have the finite scope described there.

**Standing.** Author-recorded proof and exact author checks, tier 0. No
independent examination or Lean proof is claimed. The checks do not prove
noncollision for arbitrary positive-conductor words.

## Roadmap

The stated result is established at author standing. Its role and remaining
limitations are explained in the
[[research/models_computation/constructive_cycle_residuals/whole_word_reachability|whole-word cycle-exclusion sketch, whose noncollision link remains open]].
