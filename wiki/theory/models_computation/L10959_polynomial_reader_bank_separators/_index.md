---
name: theory/models_computation/L10959_polynomial_reader_bank_separators
title: "Exact separators for polynomial reader sub-cones"
desc: "Five finite marked-path and globally polynomial arithmetic-product cones fail the same 1294 literal rows."
tags: []
sources: []
id: "L10959"
statement: "On the 1294 exact literal rows retained by L10953, no nonnegative combination of any one of the five precisely defined banks in the proof satisfies every prescribed positive margin. The banks have respectively 211,436,3376,21944 and 16256 columns. The last consists of the 127 globally polynomial members of the fixed 511-body raw pool and all 127^2 correlated products. Exact nonnegative integer duals certify all five infeasibilities. This does not classify the discarded factors after ordinary gating or exclude masked products from the full bank."
status: "proved"
tier: 0
depends_on: ["L10953"]
created: "2026-10-29T00:00:00Z"
updated: 2026-10-29T05:18:28Z
---

# Exact separators for polynomial reader sub-cones

[[theory/models_computation/_index|..]]

[[theory/models_computation/L10959_polynomial_reader_bank_separators/_proof|_proof]]: Argument, imported premises, and exact scope.

[[theory/models_computation/L10959_polynomial_reader_bank_separators/evidence/_index|evidence/]]: Finite domains, exact arithmetic and replay limits.

***

**Dependency role.** [[theory/models_computation/L10953_correlated_joint_bank_certificates/_index|L10953 supplies the unchanged literal rows and the complete raw-body definitions]].

[[theory/models_computation/L10956_zero_exponent_natural_payers/_index|L10956 motivates the polynomial marked-path restriction]]; it does not justify deleting a raw factor before the full arithmetic gate. The certificates remain scoped to the exact five banks.

**Standing.** Author-recorded, tier 0. No independent adversarial examination
or formal verification has been completed. Finite checks certify only their
stated finite subjects; the infinite conclusions rest on the proof and its
explicit premises.

## Roadmap

The stated result is closed at author standing. The
[[research/models_computation/correlated_arithmetic_readouts|whole-integer construction sketch]]
keeps the all-source payer and complete paying-cone obligations open.
The [proof](_proof.md) gives the argument; the
[evidence page](evidence/_index.md) gives the exact replay and its limits.
