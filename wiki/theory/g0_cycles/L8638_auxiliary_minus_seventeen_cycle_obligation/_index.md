---
name: theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation
desc: "A compatible nonpure paired 3N-17 cycle would refute uniform seeded confinement; defects 16 and 32 are excluded."
id: "L8638"
statement: |
  For positive ordinary odd N with 17 not dividing N, consider the
  native map N -> (3N-17)/2^v2(3N-17), restricted to positive values
  and exponent cycles made of R_s=(1^s,2,2), s=0,1,2.
  If such a cycle is not the pure cycle 73,101,143,103 of word1122,
  then there exists a positive ordinary open paired 3x+1 path
  from a crossing seed to a negative zero-debt endpoint. Consequently
  the universal seeded bound L8625, and the sufficient fuel bound L8636,
  would be false. For a nonpure auxiliary cycle with b0 paired blocks
  and S ones, delta=2b0-S is a positive multiple of16. No such cycle
  has delta=16 or32. Any remaining one has delta>=48 and b0>=83.
  This implication supplies no closed ordinary 3x+1 cycle and does not
  refute the restricted least-cycle exclusion.
status: "proved"
depends_on: ["L8635"]
tier: 0
created: 2026-10-29T13:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation/_proof|_proof]]: A compatible nonpure paired 3N-17 cycle would refute uniform seeded confinement; defects 16 and 32 are excluded.

[[theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation/evidence/_index|evidence/]]: Exact replay of the stated L8638 domain.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in [_proof.md](_proof.md). No independent verification is claimed.

[[theory/g0_cycles/L8635_ternary_free_paired_fuel/_index|L8635 supplies the exact shifted-carry table]]. L8625 and L8636 appear only as hypothetical conclusions refuted by the constructed open pair; neither is used as a proved premise.

The [[research/g0_cycles/nonone_returns/fuel_packets/_index|fuel and complete-return argument]] states the route to the restricted ordinary-cycle exclusion and its remaining cumulative-price gap.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8638_auxiliary_minus_seventeen_cycle_obligation/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/fuel_packets/evidence/_index|shared evidence account]] gives exact domains, arithmetic and limitations. A successful finite replay confers no independent tier.

## Roadmap

The stated auxiliary $3N-17$ obligation and defect-16/32 exclusions are closed at author standing (tier 0; no independent review or Lean formalization). Discharging the remaining nonpure auxiliary-cycle obligation or isolating a pure ordinary-source supplier in [[research/g0_cycles/nonone_returns/fuel_packets/_index|the fuel-packets sketch]] remains open.
