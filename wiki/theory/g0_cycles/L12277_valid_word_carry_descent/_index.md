---
name: theory/g0_cycles/L12277_valid_word_carry_descent
desc: "Valid-word carries have full support; positive carries give a conditional ordinary coefficient-mass descent."
tags: []
sources: []
id: L12277
statement: >-
  Fix coprime totals A,K, an odd prime mu, c prime to 2mu, and D=2^A-mu^K nonzero. Two distinct minimum-depth closed rational unit words have different actual quotient coefficients at every power-basis position. Hence an integral carry c(f-f')=(beta^A-mu)Q between them has full support; for K>1 it cannot be a nonzero monomial carry. If the first source is ordinary positive, the second word is positive and Q_i>0 at every position, then the second source is ordinary positive and its positive integer coefficient mass decreases by sum Q_i>=K. For c>0,D>0 a nonzero coordinatewise decrease f>=f' guarantees that sign condition by the positive cyclic Green inverse. The proof gives exact row and class conditions and necessary finite height bounds for compensated positive carries; no uniform word supplier or noncoprime extension is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T09:30:00Z
updated: 2026-10-29T11:38:38Z
---

# theory/g0_cycles/L12277_valid_word_carry_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12277_valid_word_carry_descent/_proof|_proof]]: Valid-word carries have full support; positive carries give a conditional ordinary coefficient-mass descent.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) establishes only
the stated interface. The uniform positive unit-cycle exclusion remains open.

## How to verify

Read the proof and run:

```sh
uv run --no-sync python wiki/research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/evidence/main.py
```

[[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/evidence/_index|The evidence declares the exact finite inputs and replay scope]].
Finite tests do not prove a uniform supplier.

## Roadmap

The stated interface has no open obligation at author standing.
[[research/g0_cycles/cyclic_lag_minors/closing_norms/representatives/_index|The whole-source selection problem and its remaining gap]]
keep the target distinct from these conditional tools.

[[theory/g0_cycles/L12279_fixed_total_carry_supplier_equivalence/_index|L12279 identifies the fixed-total supplier's logical strength]]
without asserting that a global compensated descent construction is impossible.
