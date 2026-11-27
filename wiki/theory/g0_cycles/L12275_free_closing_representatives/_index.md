---
name: theory/g0_cycles/L12275_free_closing_representatives
desc: "Free paired closing representatives detect nonclosure at coprime totals; matched components retain an essential lcm qualification."
tags: []
sources: []
id: L12275
statement: >-
  Let w be a positive-exponent odd word of length K and total A, mu an odd prime, c prime to 2mu, and D=2^A-mu^K nonzero. At coprime totals, in the minimum-depth beta and alpha orders of the proof, some pair of nonzero free remainders c*f-gamma*Q has norm gcd not divisible by |D| if and only if D does not divide cS. Arbitrary fixed finite coefficient congruences on Q at 2 and mu may also be imposed. At arbitrary totals, the analogous free pair in each matched homogeneous cyclotomic component detects exactly failure of D_d dividing cS; jointly the components detect failure of lcm_d D_d dividing cS. These are existence and divisibility statements, not uniform height bounds or statements about every Q.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T09:30:00Z
updated: 2026-10-29T09:30:56Z
---

# theory/g0_cycles/L12275_free_closing_representatives

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12275_free_closing_representatives/_proof|_proof]]: Free paired closing representatives detect nonclosure at coprime totals; matched components retain an essential lcm qualification.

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
