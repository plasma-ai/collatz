---
name: theory/g2_divergence/L4674_mersenne_carry_box_price
title: Deep Mersennes defeat a fixed carry entrance box
desc: Every actual slope-43/64 entrance with count defect at most three and carry at most
  sixteen is unpaid through eleven cuts at Mersenne depth at least 35.
tags: []
sources: []
id: L4674
statement: 'Let n=2^d-1 with d>=35. Suppose y_0 is a positive integer and

  y_0+1=(43/64)3^Delta(n+1)+b for an integer |Delta|<=3 and a real

  |b|<=16. For every integer 0<=r<=11, J_9(T^r(y_0))>=J_9(n),

  where J_9(x)=2^v2(x+1) oddpart(x+1)^9. Thus this fixed entrance

  box with at most eleven forward cuts supplies no cheaper source

  for any of these Mersenne inputs.'
status: proved
tier: 0
depends_on: []
created: '2026-10-27T18:00:00Z'
updated: 2026-10-27T18:21:31Z
---

# Deep Mersennes defeat a fixed carry entrance box

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4674_mersenne_carry_box_price/_proof|_proof]]: A valuation split bounds every possible positive integer entrance and every allowed cut.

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
