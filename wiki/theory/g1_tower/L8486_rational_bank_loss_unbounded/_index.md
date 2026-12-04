---
name: theory/g1_tower/L8486_rational_bank_loss_unbounded
desc: Rational natural-unit cycles with every bank above one have unbounded mean loss at every exponent floor.
tags: []
sources: []
id: L8486
statement: |
  For each (q,s) in {(3,1),(3,-1),(5,1)} and every integer h>=1,
  there are positive rational cycles 2^K_i*m_(i+1)=q^D_i*m_i+s
  with all D_i,K_i>=h, every bank greater than one, and each reduced
  bank numerator and denominator coprime to 2q, whose means
  (99/100)(sum K_i)/t are unbounded. Explicitly, choose any d>=h,
  alpha=d log2 q, k=ceil(alpha), t=2^(k+2), and N_j=ceil(j alpha)
  for s=1 or N_j=floor(j alpha) for s=-1, with N_0=0.
  Take D_i=d, K_i=N_(i+1)-N_i and C_i=1. The unique rational cycle
  has all banks greater than one and mean at least (99/100)floor(alpha).
  No assertion that these banks are integers is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:08:38Z
updated: 2026-10-28T02:19:11Z
---

# theory/g1_tower/L8486_rational_bank_loss_unbounded

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8486_rational_bank_loss_unbounded/_proof|_proof]]: Rational natural-unit cycles with every bank above one have unbounded mean loss at every exponent floor.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is recorded. The [proof](_proof.md) is elementary and
does not import an unverified arithmetic theorem.

This rules out replacing integer closure by positive rational banks and real lower bounds. It does not refute L3789.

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
