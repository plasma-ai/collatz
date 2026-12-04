---
name: theory/models_computation/L9609_native_signed_splice_cost
title: "L9609: native long-target separation and exact signed seed costs"
desc: "An offset-149 descent requires every terminating representative above the source cap; exact symbolic lifting compares all canonical cut costs."
tags: []
sources: []
id: L9609
statement: "For the ordinary shortcut 3x+149 map, the cycle through 19 has maximum 58900 and least period 59, and the cycle through 667 has maximum 11596 and least period 42. Below 58900 the only cycles are the latter and {149,298}. Every proper-arc splice from the 19-cycle to the nonalternating smaller cycle using an ordinary positive seed that reaches 1 requires t<0, and every such seed exceeds 58900. In the odd-start family there are exactly 1533 primitive source/target cut certificates, their retained lengths are at most 9, and every terminating seed is at least 2^33+667. The least canonical power-endpoint seed over all such odd-start cuts and repeated target displays has 456387487 bits and occurs at h=-48; restricting to h>0 raises the least such bit length to 1526164224. The exact words and symbolic seed formulas are in the proof. Using the 667-cycle as source gives a native cycle of normalized minimum greater than one with no smaller nonalternating target. Both primitive conductors are 149, so none of these assertions is a unit-source counterexample or transfer."
status: proved
tier: 0
depends_on: [L9605, L9606, L9607]
created: 2026-10-29T02:15:00Z
updated: 2026-10-29T02:34:52Z
---

# L9609: native long-target separation and exact signed seed costs

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9609_native_signed_splice_cost/_proof|_proof]]: Full source and target words, complete graph coverage, all primitive cuts and symbolic prime-adic seeds certify the native separation.

***

**Standing.** Author-recorded, tier 0, including explicitly bounded exact
enumerations. The [proof](_proof.md) gives the words, full numerators,
symbolic ordinary seeds and scope of each finite check. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/evidence/_index|executable evidence]]
reconstructs all phases, enumerates the complete graph and every cut, and
compares seed values without expanding their binary digits.

This separates signed selection from positive seed-shift or capped-seed
substitutes on a complete native example. It also shows that a positive-h
normal form preserves output existence but need not preserve optimal seed
cost. Literal unit source closure remains the missing ingredient in the
universal supplier.

## Roadmap

The stated native certificates, finite exclusions and symbolic minima are
proved as author work. The
[[research/models_computation/finite_binary_carry_surgery/whole_word_selection/preterminal_splices/signed_selection/_index|ordinary unit-source implication]]
remains open; this native example supplies no unit transfer.
