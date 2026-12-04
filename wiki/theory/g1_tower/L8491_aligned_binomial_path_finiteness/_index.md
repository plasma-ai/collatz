---
name: theory/g1_tower/L8491_aligned_binomial_path_finiteness
desc: A fixed smooth-binomial exponent cannot support an infinite aligned path under the pointwise toll floor.
tags: []
sources: []
id: L8491
statement: |
  For (q,s) in {(3,1),(3,-1),(5,1)}, define r(a)=v2(q^a-s) and
  m(a)=(q^a-s)/2^r(a), for integers a>=1. An aligned transition chooses D>=1,
  a_next=a+D, K=r(a_next)-r(a)>=1, and C=(q^D-1)/2^r(a).
  It has positive integer banks and toll prime to 2q and satisfies
  2^K m(a_next)=q^D m(a)+s C. For s=1 there is no infinite sequence of such
  transitions from a fixed a_0 satisfying C_i^1000<=2^(951 K_i) at every edge.
  For (q,s)=(3,-1), every sequence of aligned positive-K transitions has length
  at most one, even without the toll bound.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T03:52:05Z
updated: 2026-10-28T03:52:05Z
---

# theory/g1_tower/L8491_aligned_binomial_path_finiteness

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8491_aligned_binomial_path_finiteness/_proof|_proof]]: A fixed smooth-binomial exponent cannot support an infinite aligned path under the pointwise toll floor.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is recorded. The [argument](_proof.md) states its full scope.

The alignment hypothesis is explicit. Nonaligned transitions can obey the same pointwise floor and destroy its monotone parameter accounting.

## How to verify

Read the argument and the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/evidence/_index|finite evidence and its limitations]].
From the repository root, run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/evidence/main.py

The executable checks support finite instances; they do not replace the proof
of an infinite statement.

## Roadmap

This proposition is settled at author standing. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/growing_path_transfer/_index|cycle-to-path sketch]]
keeps the generalized-cycle and growing-path targets open.
