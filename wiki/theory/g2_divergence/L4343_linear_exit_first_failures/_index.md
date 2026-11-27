---
name: theory/g2_divergence/L4343_linear_exit_first_failures
title: Genuine delayed linear exit banks and exact first failures
desc: |
  Genuine delayed linear exit banks and exact first failures.
tags: []
sources: []
id: L4343
statement: |
  On one ordinary positive ternary shortcut orbit tending to infinity,
  let T range over any cofinal set of exits from expanding runs, y=z_T odd,
  K_(T,j)=(1+y)P_(T+j)-y*P_(T+j+1). Then K_(T,0)=a_T(1,-z),
  with original price 2y+1. For every R>=0 and every cutoff, at most
  R+1 such exits beyond the cutoff admit integer weights with odd genuine
  multiplier, zeros at shifts 0,...,R, and a finite first nonzero shift.
  Two exits with moment-cancelling weights have the exact nonzero
  first-branch formula in the proof, including ties of contracting depth.
  The complete image can be made rank two by adjoining a further delayed
  bank. No useful bound on its span, price or primitive height is asserted.
status: proved
tier: 0
depends_on: [L4335]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:48:26Z
---

# Genuine delayed linear exit banks and exact first failures

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4343_linear_exit_first_failures/_proof|_proof]]: Exact argument, full coefficient accounting and control scope.

***

**Standing.** Author-recorded proof, tier 0. No independent review or Lean verification is asserted.

**How to verify.** Read [[theory/g2_divergence/L4343_linear_exit_first_failures/_proof|the complete proof and its control scope]]. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/evidence/_index|The finite evidence]] reconstructs the stated witnesses from exact inputs. It does not establish divergence or replace the universal argument.

## Roadmap

The stated lemma is closed at author standing. [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/_index|The same-source supplier sketch]] still owes useful primitive height and does not settle L528.
