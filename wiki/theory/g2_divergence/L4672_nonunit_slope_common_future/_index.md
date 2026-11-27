---
name: theory/g2_divergence/L4672_nonunit_slope_common_future
title: Nonunit slopes separate bounded carry from common futures
desc: Divergent common futures force the actual residual to infinity when the initial slope
  has a prime factor other than two or three.
tags: []
sources: []
id: L4672
statement: 'Let two positive integer shortcut Collatz orbits x_t,y_t tend to

  infinity and share a forward state. For a fixed a_0>0 outside

  {2^r 3^s:r,s are integers}, put a_t=a_0 3^(O_y(t)-O_x(t)) and

  b_t=y_t+1-a_t(x_t+1). Then |b_t| tends to infinity. In particular

  an a_0=43/64 coupling of such orbits cannot have cofinal bounded

  intercepts, or cofinal returns to a finite carry-state set.'
status: proved
tier: 0
depends_on: []
created: '2026-10-27T18:00:00Z'
updated: 2026-10-27T18:21:31Z
---

# Nonunit slopes separate bounded carry from common futures

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4672_nonunit_slope_common_future/_proof|_proof]]: Fixed-window slopes form a finite set disjoint from the prescribed slope class.

***

All proofs and computations on these pages are author-recorded, tier 0.
No independent review or formal verification is asserted. A theorem whose
hypotheses include a carry-return condition proves the conditional implication
only; none of these pages supplies that condition for every divergent H2 orbit.


Read the [complete argument](_proof.md) for the exact hypotheses and scope.

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter places this result among ordinary positive-orbit obstructions]].

## How to verify

Read the proof. The [[theory/g2_divergence/L4673_paid_translate_bank_escape/evidence/_index|shared exact evidence]] replays the specified
finite guards, cycles, prices and positive completions. It does not replace
the quantified deductions in the proof or supply an infinite input orbit.

## Roadmap

The stated result is complete at author standing. The
[[research/g2_original_source_carry/_index|original-source sketch separates the proved consumers from the missing arbitrary-H2 recurrence and complete gap bound]].
