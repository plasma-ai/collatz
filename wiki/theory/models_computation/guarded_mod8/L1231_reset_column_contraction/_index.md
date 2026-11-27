---
name: theory/models_computation/guarded_mod8/L1231_reset_column_contraction
desc: "A positive gap between reset-word column subspaces gives contraction uniform in all ancillary letter twists."
tags: []
sources: []
id: L1231
statement: |
  For a finite deterministic group lift with a strictly positive
  stationary base measure pi, fix a unitary representation and let P_w
  be the pi-orthogonal projection onto the column subspace of a reset
  word w. If a set S of distinct reset words of common length n satisfies
  sum_(w in S)(I-P_w)>=gamma I, gamma>0, then every normalized n-step
  transfer with arbitrary ancillary unitary letter twists has squared
  norm at most 1/(1+2^-n gamma). The bound is independent of ancillary
  dimension and twists. Right-padding a reset word preserves its column
  subspace; duplicated padded words must be removed before testing the
  inequality. [Group-lift and transfer conventions: proof.]
status: proved
tier: 0
depends_on: []
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:23:25Z
---

# theory/models_computation/guarded_mod8/L1231_reset_column_contraction

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1231_reset_column_contraction/_proof|_proof]]: A positive gap between reset-word column subspaces gives contraction uniform in all ancillary letter twists. Complete argument at author standing.

[[theory/models_computation/guarded_mod8/L1231_reset_column_contraction/window_memory|window_memory]]: The 111-count phase has an exact twist-independent two-step contraction.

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
