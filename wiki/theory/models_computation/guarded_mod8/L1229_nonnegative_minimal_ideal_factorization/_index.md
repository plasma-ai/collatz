---
name: theory/models_computation/guarded_mod8/L1229_nonnegative_minimal_ideal_factorization
desc: "The minimal ideal of a finite strongly connected unkillable 0/1 matrix monoid has canonical nonnegative Rees factors."
tags: []
sources: []
id: L1229
statement: |
  Let M be a finite monoid of square 0/1 matrices, closed under
  ordinary matrix multiplication, with no zero element and strongly
  connected union of supports. Its minimal two-sided ideal K admits
  canonical factors C_i g R_lambda, all triples occurring, where C_i
  and R_lambda have 0/1 entries and g ranges over a transitive permutation
  group of degree r=min_(A in M) rank(A). A chosen idempotent E in K
  has E=CR and RC=I_r; for A in K the factors are
  g_A=RAC, C_A=ACg_A^-1, R_A=g_A^-1RA. Every sandwich R_lambda C_i
  belongs to the permutation group. Right multiplication by a generator
  is a deterministic row-index action with group increment
  gamma(lambda,b)=R_lambda D_b C. No locality or arithmetic mixing of
  this row-index reader is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:23:25Z
---

# theory/models_computation/guarded_mod8/L1229_nonnegative_minimal_ideal_factorization

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1229_nonnegative_minimal_ideal_factorization/_proof|_proof]]: The minimal ideal of a finite strongly connected unkillable 0/1 matrix monoid has canonical nonnegative Rees factors. Complete argument at author standing.

***

The [complete argument](_proof.md) establishes the statement at its specified scope.

**Dependency roles.** The proof is elementary and consumes no other claim.

## Standing and scope

Proved, tier 0, author-recorded. No independent verification or acceptance is asserted.
This does not prove or refute YAH Conjecture 4.13.

## How to verify

Read the mathematical argument. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/reset_configurations/evidence/main.py`.
The [[research/models_computation/guarded_mod8_termination/reset_configurations/evidence/_index|evidence account states its finite coverage and limitations]].
The universal assertions rest on the proof, not on numerical samples.

## Roadmap

The stated result is complete at author standing.
[[research/models_computation/guarded_mod8_termination/configuration_frontier|The configuration frontier retains the general support, boundary, wall-supply and termination-certificate gaps]].
