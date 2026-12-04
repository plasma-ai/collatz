---
name: theory/g1_tower/L8485_uniform_path_cycle_equivalence
desc: Uniform cycle loss is equivalent to a paid path bound at the same slack; repetition also proves P5 sufficiency.
tags: []
sources: []
id: L8485
statement: |
  Fix (q,s) in {(3,1),(3,-1),(5,1)}, h>=1 and 0<sigma<1.
  For a positive integer path 2^K_i*m_(i+1)=q^D_i*m_i+s*C_i with
  all banks and tolls coprime to 2q and D_i,K_i>=h, put
  F_sigma=(1-sigma)sum K_i-sum log2 C_i. The existence of A>=0
  bounding F_sigma<=A*t on every t-edge cycle is equivalent to the
  existence of A,B>=0 such that every w-edge path from M to n obeys
  F_sigma<=A*w+log2 M+sigma*log2 n+B. Replacing the coefficient of
  log2 M in this path bound by 1+sigma gives the same existence assertion.
  Moreover, if for some 0<eta<1/100 and fixed A0,B0>=0 every such path
  satisfies sum(K_i-log2 C_i)<=(1+eta)log2 M+eta(log2 n+N)
  +w[A0+B0 log2(1+N/w)], where N=sum K_i, then the cycle mean
  ((99/100)N-sum log2 C_i)/t is uniformly bounded.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:08:38Z
updated: 2026-10-28T02:19:11Z
---

# theory/g1_tower/L8485_uniform_path_cycle_equivalence

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8485_uniform_path_cycle_equivalence/_proof|_proof]]: Uniform cycle loss is equivalent to a paid path bound at the same slack; repetition also proves P5 sufficiency.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is recorded. The [proof](_proof.md) is elementary and
does not import an unverified arithmetic theorem.

This identifies the strength of the proposed uniform path estimate. It proves neither that estimate nor L3789.

## How to verify

Read the proof and the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/evidence/_index|declared finite checks and their limitations]].
From the repository root, run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/evidence/main.py

The executable checks do not replace the argument for an infinite statement.

## Roadmap

The stated proposition is complete at its stated scope. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/whole_word_closure/_index|whole-word construction sketch]]
identifies the still-open period-uniform integer-cycle problem.
