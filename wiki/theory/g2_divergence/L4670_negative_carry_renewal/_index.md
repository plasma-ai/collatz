---
name: theory/g2_divergence/L4670_negative_carry_renewal
title: Negative carry and a complete renewal envelope
desc: Cofinal negative carry transfers divergence; negative-interval returns with a whole-future
  gap bound transfer H2 without bounded count defect.
tags: []
sources: []
id: L4670
statement: 'Let x_t and y_t be positive integer shortcut Collatz orbits and let

  a_t=a_0 3^(O_y(t)-O_x(t)), b_t=y_t+1-a_t(x_t+1), for fixed a_0>0.

  If x_t tends to infinity and b_t<=1 cofinally, then y_t tends to infinity.

  Suppose t_i is a strictly increasing sequence of nonnegative integers,

  0<beta<=B, and -B<=b_(t_i)<=-beta for every i. For an integer h>=1

  with (3/2)^h beta>B, put E_i=sup_(j>=i)(8(t_(j+1)-t_j)-2(t_j-t_i)).

  Then D(y_(t_i))<=(15/4)h+(27/32)E_i, where D(v)=sup_(s>=0)

  (3v2(T^s(v)+1)-2s). Thus divergent input and finite liminf E_i imply

  that the same original output is divergent and H2. No bound on the

  odd-count defect or the slope is required.'
status: proved
tier: 0
depends_on:
- L4506
created: '2026-10-27T18:00:00Z'
updated: 2026-10-27T18:21:31Z
---

# Negative carry and a complete renewal envelope

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4670_negative_carry_renewal/_proof|_proof]]: A positivity argument for divergence followed by a bound for every future output odd run.

***

All proofs and computations on these pages are author-recorded, tier 0.
No independent review or formal verification is asserted. A theorem whose
hypotheses include a carry-return condition proves the conditional implication
only; none of these pages supplies that condition for every divergent H2 orbit.


Read the [complete argument](_proof.md) for the exact hypotheses and scope.
\n**Dependency role.**
[[theory/g2_divergence/L4506_depth_envelope_h2_transfer/_index|L4506 turns cofinally bounded full depth envelopes into H2]].

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter places this result among ordinary positive-orbit obstructions]].

## How to verify

Read the proof. The [[theory/g2_divergence/L4673_paid_translate_bank_escape/evidence/_index|shared exact evidence]] replays the specified
finite guards, cycles, prices and positive completions. It does not replace
the quantified deductions in the proof or supply an infinite input orbit.

## Roadmap

The stated result is complete at author standing. The
[[research/g2_original_source_carry/_index|original-source sketch separates the proved consumers from the missing arbitrary-H2 recurrence and complete gap bound]].
