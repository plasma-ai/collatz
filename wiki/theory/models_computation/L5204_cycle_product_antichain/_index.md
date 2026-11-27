---
name: theory/models_computation/L5204_cycle_product_antichain
title: "L5204: positive cycles of one type form a label antichain"
desc: "A symmetric product identity forbids strict coordinatewise domination between positive cycles with the same displayed period and odd count."
tags: []
sources: []
id: L5204
statement: "For odd m>1 and positive odd s, every positive odd-denominator rational cycle of the shortcut mx+s map with displayed period p and k odd steps satisfies product_i (2(m-1)n_i+s)/((m-1)n_i+s)=m^k. Two such cycles with the same p and k cannot be paired so that every label of one is at most its partner and at least one inequality is strict."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T08:30:00Z
updated: 2026-10-27T08:45:19Z
---

# L5204: positive cycles of one type form a label antichain

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5204_cycle_product_antichain/_proof|_proof]]: A centered branch identity telescopes, and each resulting factor is strictly increasing.

***

The type (p,k) refers to a displayed itinerary, which may repeat a
shorter cycle. The [proof](_proof.md) uses all labels symmetrically.
For m=3 the product is product_i (4n_i+s)/(2n_i+s)=3^k.

**Standing.** Proved at author-recorded tier 0, without independent
review. The identity also holds when s is negative and the displayed
factors are defined, but the monotonicity conclusion here assumes s>0.

## Verification

Read the telescoping identity and strict monotonicity proof. Exact
product checks and a crossing-label example are included in

    uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/evidence/main.py

## Roadmap

[[research/models_computation/finite_binary_carry_surgery/coupled_exchanges|Same-type exchange surgery]]
must lower the maximum while raising some other labels. This rules
out pointwise-descent selection, not maximum descent or arbitrary
parity-word surgery. It supplies no unit-integrality argument.
