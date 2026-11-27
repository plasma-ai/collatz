---
name: theory/models_computation/guarded_mod8/L1236_fixed_denominator_joint_bracket_failure
desc: "All cyclic 111-free words with 16 ones and length 25 fail the specified joint reset bracket."
tags: []
sources: []
id: L1236
statement: |
  For the joint marked-S3 and two C3 readers and exact pooling of L1233,
  every cyclic 111-free parity word with 16 ones and length 25 fails
  the simultaneous positive mixed-bracket condition. Its denominator is
  9492289; all 125 such words have nonzero numerator modulo it. The
  attained 32 multiplicative cosets of <2>, each of order 296634, cover
  all nonzero residues. Over these cosets the minimum of the maximum
  frequency divided by top rate is 216825/197756 in the forward
  direction and 53900/49439 in the exactly pooled reverse direction.
  Both exceed the certified upper growth allowance 50719/50000.
status: proved
tier: 0
depends_on: ["L1233"]
created: 2026-10-25T02:32:00Z
updated: 2026-10-25T02:39:20Z
---

# theory/models_computation/guarded_mod8/L1236_fixed_denominator_joint_bracket_failure

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1236_fixed_denominator_joint_bracket_failure/_proof|_proof]]: All nonzero numerator cosets and all 125 eligible length-25 words fail the specified mixed brackets.

***

The [complete argument](_proof.md) states the definitions, hypotheses and proof.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1233_joint_reset_guarded_comparison/_index|L1233 supplies the specified joint cells and the maximum-degree crossing argument]].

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
