---
name: theory/models_computation/guarded_mod8/L1233_joint_reset_guarded_comparison
desc: "The two nonlocal C3 reset types mix jointly and satisfy the guarded K8 comparison."
tags: []
sources: []
id: L1233
statement: |
  The two nine-state C3 lifts D0(r)=r+1 mod 9 and respectively
  D1(3q+l)=3q and D1(3q+l)=3q+(0,1,0)_l have joint recurrent base
  {(0,0),(0,1),(1,1),(1,2),(2,0),(2,2)}, stationary weights
  (12,8,6,4,2,3)/35, and uniform contraction for every nontrivial joint
  phase character with five-step squared norm at most 160/161 against
  arbitrary ancillary unitary twists. Natural upper triangular values
  with any fixed finite number of marked-S3 permutation or permutation
  tensor either-lift diagonal blocks admit the guarded comparison of the
  proof, for arbitrary natural crossings and markers, provided the lower
  value has positive actual free-degree relevance after the selected common
  boundaries. No finite-range upper, or natural upper of the same class,
  makes the pair lexicographically weak on every Omega_H shortcut step.
  On K8 every one of the 1944 forward and 1458 exactly pooled reverse
  mixed brackets is positive, with minimum lower bounds
  2222062/113779771875 and 3874687/159291680625. The boundary, actual
  endpoint support and free-degree conditions are those stated in the proof.
status: proved
tier: 0
depends_on: ["L1221", "L1222", "L1226", "L1230", "L1231", "L1232"]
created: 2026-10-25T02:32:00Z
updated: 2026-10-25T02:39:20Z
---

# theory/models_computation/guarded_mod8/L1233_joint_reset_guarded_comparison

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1233_joint_reset_guarded_comparison/_proof|_proof]]: Joint phase law, reduced mixed kernels, positive K8 brackets and the guarded comparison.

***

The [complete argument](_proof.md) states the definitions, hypotheses and proof.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_index|L1221 supplies the exact ordinary-reader arithmetic support]]. [[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_index|L1222 supplies actual guarded walls and the polynomial configuration comparison]]. [[theory/models_computation/guarded_mod8/L1226_bounded_killed_interior_comparison/_index|L1226 supplies summable macro truncation in its fixed-cutoff order]]. [[theory/models_computation/guarded_mod8/L1230_zero_run_reset_guarded_comparison/_index|L1230 supplies the one-letter-reset component and same-type brackets]]. [[theory/models_computation/guarded_mod8/L1231_reset_column_contraction/_index|L1231 supplies the reset-output variance and projection estimate]]. [[theory/models_computation/guarded_mod8/L1232_multiletter_reset_guarded_comparison/_index|L1232 supplies the multi-letter-reset component and same-type brackets]].

## Standing and scope

Proved, tier 0, author-recorded. No independent verification, formal proof
or acceptance is asserted. This is neither a proof nor a refutation of
YAH Conjecture 4.13. Computational checks support the written argument
only at the finite domains they explicitly enumerate.

## How to verify

Read the argument. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/finite_lift_comparison/evidence/main.py`.

[[research/models_computation/guarded_mod8_termination/finite_lift_comparison/evidence/_index|The evidence account states exact domains, arithmetic and limitations]].

## Roadmap

The stated result is complete at author standing. [[research/models_computation/guarded_mod8_termination/configuration_frontier|The configuration frontier retains arithmetic wall supply, actual boundary relevance and the missing termination sequence]].
