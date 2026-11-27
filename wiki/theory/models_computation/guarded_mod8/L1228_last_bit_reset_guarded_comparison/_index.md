---
name: theory/models_computation/guarded_mod8/L1228_last_bit_reset_guarded_comparison
desc: "Joint last-bit reset components admit a nonnegative guarded comparison under uniform fiber mixing and a two-bit bracket."
tags: []
sources: []
id: L1228
statement: |
  Let a joint last-bit group cocycle h take values in G-prime, and let N
  be the normal closure of its curvature. Assume uniform finite-block
  contraction on every irreducible representation nontrivial on N,
  against all ancillary letter twists. Include every permutation factor
  and the boundary-adjusted quotient reader in the ordinary marked group G.
  Consider natural upper triangular binary values with diagonal blocks
  P_b or P_b tensor the joint action (q,l)->(q*h(l,b),b), arbitrary natural
  forward crossings and markers, and any fixed finite block count. Fix the
  common canonical boundaries of the proof and their actual terminal fiber
  over S. If the lower value has positive free-degree relevance there and
  log_2(a)/(8|G||N|)-m*b_(eta,c)>0 for every two-bit decoration and
  compatible tail configuration, no finite-range upper, nor a natural upper
  in the same joint class, makes the pair lexicographically weak on every
  Omega_H shortcut step. For the marked S3 pair and adjacent-11 C3 phase,
  K6 verifies all 144 brackets with lower bound 9902941/3274476000.
  [Actual boundaries, support, relevance and Omega_H: proof.]
status: proved
tier: 0
depends_on: ["L1215", "L1221", "L1222", "L1227"]
created: 2026-10-25T01:13:28Z
updated: 2026-10-25T01:23:25Z
---

# theory/models_computation/guarded_mod8/L1228_last_bit_reset_guarded_comparison

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1228_last_bit_reset_guarded_comparison/_proof|_proof]]: Joint last-bit reset components admit a nonnegative guarded comparison under uniform fiber mixing and a two-bit bracket. Complete argument at author standing.

***

The [complete argument](_proof.md) establishes the statement at its specified scope.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains/_index|L1215 supplies finite positive guarded segments]]. [[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_index|L1221 identifies the quotient-enlarged arithmetic support]]. [[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_index|L1222 supplies the positional estimate and maximum-configuration comparison]]. [[theory/models_computation/guarded_mod8/L1227_last_bit_curvature_mixing/_index|L1227 supplies the curvature and abelian uniform mixing estimates]].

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
