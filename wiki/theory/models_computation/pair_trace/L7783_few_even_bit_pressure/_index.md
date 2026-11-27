---
name: theory/models_computation/pair_trace/L7783_few_even_bit_pressure
desc: "Every positive shortcut Collatz prefix with at most two even steps satisfies the realizer bit bound."
tags: []
sources: []
id: L7783
statement: |
  Let m>=1 and n>=0 be integers and suppose the first n shortcut
  Collatz steps from m have at most two even inputs.
  Write o for their number of odd inputs, lambda=3^o/2^n,
  theta=T^n(m)/lambda, and j=max(0,ceil(log_2 lambda)).
  Then theta>=j.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:26:30Z
updated: 2026-10-28T01:34:39Z
---

# theory/models_computation/pair_trace/L7783_few_even_bit_pressure

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7783_few_even_bit_pressure/_proof|_proof]]: Every positive shortcut Collatz prefix with at most two even steps satisfies the realizer bit bound.

***

The [proof](_proof.md) combines an integer odd-run bound with all 10,699
parity words of lengths one through 39 having at most two even steps.
The analytic tail covers every $n\ge40$.
Author-recorded, tier 0; no independent review is asserted.

This supplies the top three actual height layers for the
[[research/spine_potential/fixed_source_phase_discrepancy/bit_pressure|open bit-pressure construction]].
It does not establish the bound when the number of even steps grows with
the horizon.

## Verification

Run the [[research/spine_potential/fixed_source_phase_discrepancy/evidence/_index|shared evidence entry point]].
Its phase-pressure module reconstructs each least positive ordinary
realizer, verifies every branch, checks the exact integer inequality, and
checks the analytic-tail constants. The finite reduction below is part
of the claim's warrant.

## Roadmap

The stated class is closed. The full ordinary-source bound remains open.
