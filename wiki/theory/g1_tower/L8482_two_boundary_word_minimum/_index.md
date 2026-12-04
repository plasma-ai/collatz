---
name: theory/g1_tower/L8482_two_boundary_word_minimum
desc: Fixed interior words admit exact bank-unrestricted minimization with two paid boundary tolls.
tags: []
sources: []
id: L8482
statement: |
  Let (q,s) be (3,1), (3,-1), or (5,1). Fix a nonempty ordered
  interior word of positive integers (D_i,K_i,C_i), with C_i coprime
  to 2q and edge equations 2^K_i*m_(i+1)=q^D_i*m_i+s*C_i.
  Fix a positive integer base M coprime to 2q and positive integer
  boundary exponents d_0,k_0,d_1,k_1. Put A=sum D_i, B=sum K_i and let S
  be the positive composed toll in 2^B n=q^A m+s*S.
  Set r=(-s*S*q^(-A) mod 2^B), 0<=r<2^B, and u=(q^A*r+s*S)/2^B.
  Every positive integral cycle with this word and these boundary
  exponents has endpoints m=r+2^B*z,n=u+q^A*z for an integer z.
  The positivity conditions for m,n and the boundary tolls
  x=s*(2^k_0*m-q^d_0*M), y=s*(2^k_1*M-q^d_1*n) give a finite
  integer interval. The coprimalities select residue classes modulo 2q.
  If any cycle is feasible, its minimum full toll product is attained
  at the first or last feasible z in one of those residue classes.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-27T23:44:25Z
---

# theory/g1_tower/L8482_two_boundary_word_minimum

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8482_two_boundary_word_minimum/_proof|_proof]]: Fixed interior words admit exact bank-unrestricted minimization with two paid boundary tolls.

***

**Standing.** Author-recorded proof, tier 0. The [argument](_proof.md)
and its finite computational checks have no independent verification recorded.

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/_index|generalized-cycle construction sketch]]
explains the target, the remaining period-growth gap, and the scope of this result.

## How to verify

Read the argument and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/_index|exact finite coverage and controls]].
From the repository root, run:

    uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/evidence/main.py

## Roadmap

The stated result is complete at its fixed scope.
The period-uniform generalized-cycle question remains open; no higher tier is claimed.
