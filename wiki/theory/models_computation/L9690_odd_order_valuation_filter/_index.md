---
name: theory/models_computation/L9690_odd_order_valuation_filter
title: "L9690: a valuation filter for odd binary order"
desc: "In the ordinary exponent range, odd order of two modulo 2^E-3^n forces v2(n)>v2(E)."
tags: []
sources: []
id: L9690
statement: "Let n,E be positive integers with 3^n<2^E<4^n and D=2^E-3^n>1. If the multiplicative order of 2 modulo D is odd, then v2(n)>v2(E). In particular, any second canonical equality ord_D(2)=2E-r with odd r satisfies this necessary condition. This does not classify the permitted parameter set or force an ordinary source into an exceptional equality."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T06:46:00Z
updated: 2026-10-28T07:19:04Z
---

# L9690: a valuation filter for odd binary order

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9690_odd_order_valuation_filter/_proof|_proof]]: Factoring a common power of two from the exponents produces a Jacobi-symbol obstruction to odd order.

***

The [[theory/models_computation/L9690_odd_order_valuation_filter/_proof|proof uses a divisor congruent to five modulo eight]].
It strengthens the parity restriction in
[[theory/models_computation/L9683_exceptional_native_order_criteria/_index|L9683's second exceptional case]],
without using or proving a decoder or a source-forcing implication.

**Standing.** Author-recorded tier 0, with no independent or formal verification.

## Verification

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/global_peak/evidence/main.py

The bounded modular test supplements the all-parameter argument.

## Roadmap

The necessary condition is proved here. Classification and
[[research/models_computation/native_offset_descent/_index|ordinary-source coverage]] remain open.
