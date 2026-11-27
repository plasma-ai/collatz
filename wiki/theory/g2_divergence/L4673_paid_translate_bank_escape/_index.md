---
name: theory/g2_divergence/L4673_paid_translate_bank_escape
title: A fixed paid translate bank misses a shared tail
desc: Exact positive completions and rational cycles refute bounded-state and negative-interval
  coverage by 1024 paid translates and three original constructions.
tags: []
sources: []
id: L4673
statement: 'Put H(n)=(43n-101)/64 and let P be the parity word of the depth

  sequence (4,2,3,2,4), with one even step after each depth. The 1024

  integers H(n)+k, -8192<=k<=8192 and k=6 modulo 16, are positive

  and J_9-cheaper than every positive n=108655 modulo 2^20.

  Adjoin T^2 H(n), (23n-25)/32 and (1377n-1295)/2048, which are

  also originally paid on this guard. In the specified synchronous

  couplings of the proof, the rational input shadow of P(224)^infinity

  has every one of these 1027 source constructions at carry b_t>1

  for all t>=218 and odd-count defect tending to minus infinity.

  For every integer R>=24 and either n=0 or 1 modulo 3 there are

  positive completions of P(224)^R with full D(n)=12 and the forward

  J_9 floor throughout that prefix, on which all these fixed couplings

  have b_t>1 for 218<=t<=20+11R-10. These are finite-prefix

  obstructions for the displayed bank, not divergent integer examples.'
status: proved
tier: 0
depends_on: []
created: '2026-10-27T18:00:00Z'
updated: 2026-10-27T18:21:31Z
---

# A fixed paid translate bank misses a shared tail

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L4673_paid_translate_bank_escape/_proof|_proof]]: Original prices, a complete rational-cycle census, and ordinary positive pd completions with a finite forward floor.

[[theory/g2_divergence/L4673_paid_translate_bank_escape/evidence/_index|evidence/]]: Deterministic integer and rational replays of guards, fixed source prices, full envelopes, return certificates, translated cycles and controls.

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
