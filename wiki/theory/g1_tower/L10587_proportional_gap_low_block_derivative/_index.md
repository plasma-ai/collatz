---
name: theory/g1_tower/L10587_proportional_gap_low_block_derivative
desc: "An actual source input shows that the low polynomial's first Taylor order need not preserve the original-bank precision of the full scalar pair."
tags: []
sources: []
id: L10587
statement: "At h=6,a=3,eta=1 there is an integer degree-16 direct-source tuple satisfying all five descent identities with F=c0*c1*(u-1)+u^36*T, c0*c1 nonzero, whose low polynomial has order one at u=1 while F has order zero. After the entire normalization 2*3^508, its zeroth scalar pair has original-bank valuation 821 but its first derivative pair has valuation 93, below the required floor 814. Thus selecting the first nonzero Taylor coefficient of the low polynomial does not in general select a pair preserving the original-bank precision. The same valuations hold under offset negation."
status: proved
tier: 0
depends_on: ["L10563", "L10572", "L10583"]
created: '2026-10-30T00:00:00Z'
updated: 2026-10-30T00:18:45Z
---

# theory/g1_tower/L10587_proportional_gap_low_block_derivative

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10587_proportional_gap_low_block_derivative/_proof|_proof]]: Two retained flat inputs produce a low linear block whose derivative loses the original-bank precision because the full output has a nonzero lower coefficient.

***

**Standing.** Author-recorded counterexample to a specific derivative
inference, tier 0. The tape target and other low-block constructions are
not refuted.

**Dependency roles.** [[theory/g1_tower/L10563_proportional_gap_scalar_deformation/_index|L10563 defines the source identities and original bank]],
[[theory/g1_tower/L10572_proportional_gap_paid_taylor_deflation/_index|L10572 supplies the normalization and first-actual-order consumer]],
and [[theory/g1_tower/L10583_proportional_gap_full_flat_price/_index|L10583 supplies the two retained complete flat inputs]].

[[theory/g1_tower/L10587_proportional_gap_low_block_derivative/_proof|The exact construction]]
identifies the missing lower bank-derivative term.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/main.py --covering-only
```

[[research/spine_potential/g1_tower_kill_l527/proportional_gap/evidence/_index|The evidence contract]]
describes the exact retained rows and finite precision checks.

## Roadmap

The counterexample is complete at author standing. A source-sensitive
repair must establish nonvanishing of the low polynomial at 1, or pay
for vanishing of the lower derivatives of the full scalar output. The
[[research/spine_potential/g1_tower_kill_l527/proportional_gap/integral_selection|selection sketch]]
keeps those obligations open.
