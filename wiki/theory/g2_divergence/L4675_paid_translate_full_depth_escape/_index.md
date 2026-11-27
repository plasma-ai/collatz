---
name: theory/g2_divergence/L4675_paid_translate_full_depth_escape
title: A paid translate can have unbounded full initial depth
desc: An exact zero-tail completion gives growing full source envelopes while input D stays
  twelve; the global minimum excludes this specific trap.
tags: []
sources: []
id: L4675
statement: 'Let P be the parity word for unit-gap depths (4,2,3,2,4).

  For R>=8 put w=P(1110)^R, L=20+4R, O=15+3R,

  c=floor(bitlength((5*3^O+1)^3)/2)+2, and

  n=seed(w 0^c)+h*2^(L+c), where seed is the least nonnegative

  integer with the given shortcut parity word and h in {1,2,3}

  selects n=0 or 1 modulo 3. Then D(n)=12,

  m=(43n-21221)/64 is positive with J_9(m)<J_9(n), and

  D(m)>=3c-2L-103>=10R-20. A long negative-carry prefix of an

  originally paid source and bounded whole initial input D therefore

  do not imply a uniformly bounded whole initial source D.

  These completions do not satisfy a global forward J_9 minimum.'
status: proved
tier: 0
depends_on: []
created: '2026-10-27T18:00:00Z'
updated: 2026-10-27T18:21:31Z
---

# A paid translate can have unbounded full initial depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4675_paid_translate_full_depth_escape/_proof|_proof]]: A 23-step rational transient forces long output odd runs; the global original minimum excludes this particular zero shadow.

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
