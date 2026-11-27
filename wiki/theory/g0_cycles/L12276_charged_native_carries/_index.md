---
name: theory/g0_cycles/L12276_charged_native_carries
desc: "Native-divided carries preserve an exact source identity, with two-prime norm floors and all determinant charges."
tags: []
sources: []
id: L12276
statement: >-
  For an odd word with coprime totals A,K, odd prime mu, forcing c prime to 2mu and D=2^A-mu^K nonzero, let beta^K=2, gamma=beta^A-mu, and gamma*Theta=c*f be its actual-label depth identity. Every exact integer power-basis identity beta^E mu^h F=u*c*f-gamma*Q, with E,h nonnegative and u=1 or beta-1, gives F/gamma integral on an ordinary source. For nonzero F the absolute norm with all factors of 2 and mu removed, divided by |D|, is a positive integer. The beta digit recurrence, exact valuation, determinant charge 2^E mu^(hK), and literal clearing factor q^K in the proof hold. No uniform choice with subunit norm is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T09:30:00Z
updated: 2026-10-29T09:30:56Z
---

# theory/g0_cycles/L12276_charged_native_carries

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12276_charged_native_carries/_proof|_proof]]: Native-divided carries preserve an exact source identity, with two-prime norm floors and all determinant charges.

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
