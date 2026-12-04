---
name: theory/g1_tower/L8487_unrestricted_closure_toll_minima
desc: One or two free tolls at fixed exponents admit exact minimization over all positive integer banks.
tags: []
sources: []
id: L8487
statement: |
  Fix (q,s) in {(3,1),(3,-1),(5,1)}, a period t>=2 and
  positive integer exponents D_i,K_i. Put N=sum K_i, D=sum D_i,
  Delta=2^N-q^D and M=|Delta|, and assume s*Delta>0. Fix every
  positive toll coprime to 2q except one or two selected tolls.
  Let w_i=q^(sum_(j>i) D_j)2^(sum_(j<i) K_j).
  With one free toll C_j, its minimum over all positive integer natural-unit
  bank cycles is the least positive integer coprime to 2q satisfying
  C_j=-w_j^(-1)sum_(i!=j)w_i C_i modulo M.
  With two free tolls x=C_i,y=C_j, set T=sum_(k!=i,j)w_k C_k,
  alpha=-w_i w_j^(-1), gamma=-T w_j^(-1) modulo M. Their exact
  minimum product is min xy over positive x,y coprime to 2q with
  y=alpha*x+gamma modulo M. For M>1 this reduces to finitely many
  unit classes x=u+2q*a,y=v+2q*b with 0<=a,b<M; for M=1 the
  minimum is attained at all free tolls equal to one. Every feasible
  toll tuple determines a unique positive integer natural-unit bank cycle.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:08:38Z
updated: 2026-10-28T02:19:11Z
---

# theory/g1_tower/L8487_unrestricted_closure_toll_minima

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8487_unrestricted_closure_toll_minima/_proof|_proof]]: One or two free tolls at fixed exponents admit exact minimization over all positive integer banks.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is recorded. The [proof](_proof.md) is elementary and
does not import an unverified arithmetic theorem.

This removes bank cutoffs from sparse closure corrections. It complements the two-paid-boundary optimizer L8482 while leaving word and exponent selection open.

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
