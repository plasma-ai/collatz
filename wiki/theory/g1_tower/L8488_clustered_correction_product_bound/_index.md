---
name: theory/g1_tower/L8488_clustered_correction_product_bound
desc: Constant-exponent cycles with toll changes confined to one short block have a uniform product obstruction.
tags: []
sources: []
id: L8488
statement: |
  Let (q,s) be (3,1),(3,-1), or (5,1). In a positive integer
  natural-unit cycle of period t with constant exponents D,K>=1,
  put a=q^D,b=2^K and assume g=|b-a|>1 and s*(b-a)>0.
  If all tolls outside a cyclic block of r consecutive positions equal
  one, where 1<=r<=t, then product_i C_i>max(a,b)^(t-r).
  Consequently ((99/100)tK-sum_i log2 C_i)/t<(r/t-1/100)K.
  In particular r<=t/100 forces strictly negative mean.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T02:08:38Z
updated: 2026-10-28T02:19:11Z
---

# theory/g1_tower/L8488_clustered_correction_product_bound

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L8488_clustered_correction_product_bound/_proof|_proof]]: Constant-exponent cycles with toll changes confined to one short block have a uniform product obstruction.

***

**Standing.** Author-recorded proof, tier 0. No independent review or
Lean verification is recorded. The [proof](_proof.md) is elementary and
does not import an unverified arithmetic theorem.

This closes the constant-exponent construction with a correction block occupying at most one percent of the period. It does not supply the full period-uniform bound required by L3789.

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
