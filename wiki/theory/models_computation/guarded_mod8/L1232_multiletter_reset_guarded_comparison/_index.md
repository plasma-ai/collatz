---
name: theory/models_computation/guarded_mod8/L1232_multiletter_reset_guarded_comparison
desc: "A nine-state C3 lift requiring a multi-letter reset has uniform phase mixing and nonnegative guarded comparisons on K6 and K8."
tags: []
sources: []
id: L1232
statement: |
  Let D0(r)=r+1 mod 9 and D1(3q+l)=3q+(0,1,0)_l. The words
  10010 and 01001 give a uniform normalized five-step squared norm bound
  80/81 for each nontrivial C3 character, in the pi=(2,2,1)/5 norm and
  against every ancillary unitary letter twist. The minimum-ideal column
  profiles are (0,1,0),(0,2,0),(0,1,2), with backward stationary law pi.
  Natural upper triangular binary values with diagonals P_b or P_b tensor
  D_b, P a representation of the marked S3 pair, admit the delayed-reset
  comparison at arbitrary fixed finite block count and arbitrary natural
  crossings and markers. With the common synchronized boundaries of the
  proof and positive actual free-degree relevance of the lower value,
  no finite-range upper or natural upper in the same class makes the pair
  lexicographically weak on every Omega_H shortcut step. All 324 required
  brackets pass on K6 and K8, with respective lower bounds
  1397941/10232737500 and 36734717/37926590625. Separate reader types
  are not asserted jointly independent. [Boundary and relevance definitions: proof.]
status: proved
tier: 0
depends_on: ["L1221", "L1222", "L1226", "L1231"]
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:23:25Z
---

# theory/models_computation/guarded_mod8/L1232_multiletter_reset_guarded_comparison

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1232_multiletter_reset_guarded_comparison/_proof|_proof]]: A nine-state C3 lift requiring a multi-letter reset has uniform phase mixing and nonnegative guarded comparisons on K6 and K8. Complete argument at author standing.

***

The [complete argument](_proof.md) establishes the statement at its specified scope.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_index|L1221 identifies the ordinary S3 arithmetic support]]. [[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_index|L1222 supplies the actual guarded wall and configuration comparison]]. [[theory/models_computation/guarded_mod8/L1226_bounded_killed_interior_comparison/_index|L1226 supplies the controlled summable-macro truncation argument]]. [[theory/models_computation/guarded_mod8/L1231_reset_column_contraction/_index|L1231 supplies the uniform reset-column contraction mechanism]].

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
