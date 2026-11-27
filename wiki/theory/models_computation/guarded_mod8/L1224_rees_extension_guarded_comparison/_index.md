---
name: theory/models_computation/guarded_mod8/L1224_rees_extension_guarded_comparison
desc: "Nonnegative crossings through adjacent-11 Rees extensions reduce at highest degree to two-bit windows."
tags: []
sources: []
id: L1224
statement: |
  Let R_b act on C2 x {0,1} by (q,l)->(q+l*b,b). Consider natural
  block upper triangular binary values with arbitrary nonnegative crossings
  and markers, each diagonal block either P_b or P_b tensor R_b, with P a
  permutation representation of a common finite marked group G=<u,v>.
  Fix common canonical leading and low boundary words of length at least
  the block count, realized by the synchronized guarded wall in the proof.
  On its actual support S x C2, assume positive free-window relevance of
  the lower value and brackets log_2(a)/(16|G|)-m*b_(eta,c)>0 for every
  two-bit decoration and every actual tail configuration. Then no finite-range
  upper value, nor a natural upper value in the same class whose actions
  are included in G, makes the pair lexicographically weak on every
  Omega_H shortcut step. This applies to any fixed finite number of blocks.
  For permutation representations of u=(01),v=(012) in S3, the wall
  (110)^6 10 verifies all the required brackets: among 96 decorations
  the largest cyclic count is 11545/1091492 and the bracket is at least
  6722941/2182984000. Positive relevance and matched boundaries remain
  hypotheses. [free-window relevance and Omega_H: defined in the proof]
status: proved
tier: 0
depends_on: ["L1215", "L1221", "L1222", "L1223"]
created: 2026-10-24T23:53:22Z
updated: 2026-10-25T00:03:00Z
---

# theory/models_computation/guarded_mod8/L1224_rees_extension_guarded_comparison

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1224_rees_extension_guarded_comparison/_proof|_proof]]: Nonnegative crossings through adjacent-11 Rees extensions reduce at highest degree to two-bit windows. Complete argument at author standing.

***

The [complete argument](_proof.md) retains the stated hypotheses and exact scope.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1223_adjacent_pair_phase_endpoint_law/_index|L1223 supplies the independent phase endpoint law and decorated-position estimate]]. [[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_index|L1222 supplies boundary synchronization and the maximum-polynomial comparison]]. [[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_index|L1221 identifies the actual arithmetic fiber]]. [[theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains/_index|L1215 supplies the finite positive guarded segments]].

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
