---
name: theory/models_computation/guarded_mod8/L1226_bounded_killed_interior_comparison
desc: "Bounded killed interior components admit a summable macro expansion and a conditional guarded comparison."
tags: []
sources: []
id: L1226
statement: |
  Consider a natural upper block triangular binary value whose diagonal
  blocks are permutation blocks or uniformly bounded-product killed blocks.
  Both markers lie in permutation blocks. Group paths through intervening
  killed blocks into the nonnegative macro matrices Z(W,g) defined in the
  proof. Their fair-bit weighted top sum A converges to a rational matrix.
  Assume a synchronized guarded wall with actual endpoint support S kills
  each killed block on its period; its corresponding tail sums B_h are
  finite. If log_2(a)A-m B_h>=delta A entrywise for some delta>0 and
  every h in S, and the observable leading macro degree on S is positive,
  the value cannot be a lower coordinate of a lexicographically weak pair
  on all Omega_H shortcut steps beneath any finite-range upper coordinate.
  The theorem does not include initial or terminal killed markers, or
  unbounded killed products such as H_0=2S,H_1=0.
status: proved
tier: 0
depends_on: ["L1215", "L1221", "L1222"]
created: 2026-10-24T23:53:22Z
updated: 2026-10-25T00:03:00Z
---

# theory/models_computation/guarded_mod8/L1226_bounded_killed_interior_comparison

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1226_bounded_killed_interior_comparison/_proof|_proof]]: Bounded killed interior components admit a summable macro expansion and a conditional guarded comparison. Complete argument at author standing.

***

The [complete argument](_proof.md) retains the stated hypotheses and exact scope.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_index|L1222 supplies the maximum-configuration and finite-upper argument]]. [[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_index|L1221 supplies endpoint acceptance on the actual fiber]]. [[theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains/_index|L1215 supplies the finite positive wall construction]].

## Standing and scope

Proved, tier 0, author-recorded. No independent acceptance is asserted.
This is not a proof or refutation of YAH Conjecture 4.13.

## How to verify

Read the mathematical argument. From the repository root run
`uv run --no-sync python wiki/research/models_computation/guarded_mod8_termination/joint_configurations/evidence/main.py`.
The [[research/models_computation/guarded_mod8_termination/joint_configurations/evidence/_index|evidence account gives finite coverage and limitations]].
The asymptotic assertion rests on the proof, not on finite samples.

## Roadmap

The stated conditional or scoped result is complete at author standing.
[[research/models_computation/guarded_mod8_termination/configuration_frontier|The configuration frontier states the remaining endpoint, boundary, wall-supply and certificate gaps]].
