---
name: theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison
desc: "Matched arithmetic configurations compare natural values with different permutation diagonal actions."
tags: []
sources: []
id: L1222
statement: |
  Let Y be a natural block upper triangular binary matrix value with
  permutation diagonal blocks and nonnegative row and column markers. Let G
  be the joint marked group of these blocks. Suppose a cyclic 111-free
  expanding parity wall with a=3^k>2^m has the synchronized positive integer
  construction in the proof, exact endpoint support S of L1221, and strictly
  positive brackets log_2(a)/(2|G|)-m*b_(h,c) for every decorated letter c
  and every actual tail configuration h in S. If some coefficient of positive
  degree in the joint conjugation expansion of Y is positive at h in S,
  there is no finite-range totally ordered U making (U,Y) lexicographically
  weakly decreasing on all shortcut steps with source in Omega_H, for any H.
  The same conclusion holds for a natural upper value U with permutation
  diagonal blocks, provided G and the bracket include its actions too.
  Omega_H consists of n>=H with 3 not dividing n and T^i(n) not 7 modulo 8
  for 0<=i<=4. No conclusion is asserted without actual positive relevance.
status: proved
tier: 0
depends_on: ["L1215", "L1221"]
created: 2026-10-24T23:53:22Z
updated: 2026-10-25T00:03:00Z
---

# theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison

[[theory/models_computation/guarded_mod8/_index|..]]

[[theory/models_computation/guarded_mod8/L1222_joint_permutation_guarded_comparison/_proof|_proof]]: Matched arithmetic configurations compare natural values with different permutation diagonal actions. Complete argument at author standing.

***

The [complete argument](_proof.md) retains the stated hypotheses and exact scope.

**Dependency roles.** [[theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_index|L1221 supplies the exact endpoint support and progression law]]. [[theory/models_computation/guarded_mod8/L1215_scattered_subsequence_guarded_chains/_index|L1215 supplies the guarded rational family and deterministic ordered-count estimate]].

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
