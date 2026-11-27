---
name: theory/models_computation/guarded_mod8/L1230_zero_run_reset_guarded_comparison
desc: "A nine-state C3 lift with a one-letter reset has uniform phase mixing and a nonnegative guarded comparison on K8."
tags: []
sources: []
id: L1230
statement: |
  Let D0(r)=r+1 mod 9 and D1(r)=3 floor(r/3), with r=3q+l.
  For every nontrivial C3 phase character and every ancillary unitary
  letter twist, the pi=(4,2,1)/7 weighted normalized n-step norm is at
  most (sqrt(15)/4)^floor(n/2). Natural upper triangular binary values
  whose diagonals are P_b or P_b tensor D_b, with P representations of
  the marked S3 pair, admit a nonnegative delayed-reset expansion.
  For common synchronized boundary words and positive actual free-degree
  relevance of the lower value, no finite-range upper or natural upper
  in this same class makes the pair lexicographically weak on all Omega_H
  shortcut steps. This holds for any fixed finite block count and arbitrary
  natural forward crossings and markers. The 324 one-crossing macro
  brackets all pass on K8, with lower bound 4575206/10619445375.
  The analogous K6 sufficient bracket fails, with the exact negative
  witness given in the proof. [Boundaries and relevance: proof.]
status: proved
tier: 0
depends_on: ["L1221", "L1222", "L1226"]
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:23:25Z
---

# theory/models_computation/guarded_mod8/L1230_zero_run_reset_guarded_comparison

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1230_zero_run_reset_guarded_comparison/_proof|_proof]]: A nine-state C3 lift with a one-letter reset has uniform phase mixing and a nonnegative guarded comparison on K8. Complete argument at author standing.

***

The [complete argument](_proof.md) establishes the statement at its specified scope.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_index|L1221 supplies the ordinary S3 progression support]]. [[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_index|L1222 supplies actual walls and the maximum-configuration comparison]]. [[theory/models_computation/guarded_mod8/L1226_bounded_killed_interior_comparison/_index|L1226 supplies the controlled order of limits for summable macro expansions]].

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
