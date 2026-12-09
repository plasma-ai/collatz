---
name: theory/g0_cycles/L8639_next_paired_interface_half_classes
desc: "The next actual first-one cuts exclude half a selected parameter branch while retaining unequal clocks and height."
id: "L8639"
statement: |
  Let t=1+16a0, n=3+32b0 with a0,b0>=0, m=2^t*n,
  e=24m+3, j=(t+5)/2, G=3^(16m), Aunit=3^(j+1),
  V=-15(G-1)/(17G*2^(t+6)), and X=1+2^(t+6)*v with v>0,
  v=25 modulo32 and 3 dividing v. Start at the actual negative
  entrance Y=2^e X-(2*2^e+103)/17 with phases T,T.
  If the native left and right prefixes persist to their next B cuts,
  their values and times are
  Wbar=(77+27*Aunit*v)/32 at j+4,
  Zbar=(154+243*Aunit*G*(v-V))/64 at 16m+j+6.
  They satisfy Zbar=(9G/2)*Wbar+D, where
  D=(154-693G-243*Aunit*G*V)/64.
  If a0+b0 is even these native prefixes cannot coexist, and the
  failure is reached inside the first-one confinement budget.
  If a0+b0 is odd, coexistence is exactly
  v=V-90*(243*Aunit*G)^(-1) modulo128, compatible with
  v=-45*(27*Aunit)^(-1) modulo64. The right cut costs Q=7.
  The cuts differ in time by16m+2; no new synchronous seed is asserted.
status: "proved"
depends_on: ["L8631", "L8634"]
tier: 0
created: 2026-10-29T13:40:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L8639_next_paired_interface_half_classes

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8639_next_paired_interface_half_classes/_proof|_proof]]: The next actual first-one cuts exclude half a selected parameter branch while retaining unequal clocks and height.

[[theory/g0_cycles/L8639_next_paired_interface_half_classes/evidence/_index|evidence/]]: Exact replay of the stated L8639 domain.

***

**Standing.** Author-recorded proof, tier 0. The complete argument is in [_proof.md](_proof.md). No independent verification is claimed.

[[theory/g0_cycles/L8634_normalized_first_one_residue_cover/_index|L8634 supplies the two first-one values with the same residual]], and [[theory/g0_cycles/L8631_paired_first_one_division_budget/_index|L8631 pays the forced failures]]. No all-time budget is imported.

The [[research/g0_cycles/nonone_returns/fuel_packets/_index|fuel and complete-return argument]] states the route to the restricted ordinary-cycle exclusion and its remaining cumulative-price gap.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8639_next_paired_interface_half_classes/evidence/main.py
```

The [[research/g0_cycles/nonone_returns/fuel_packets/evidence/_index|shared evidence account]] gives exact domains, arithmetic and limitations. A successful finite replay confers no independent tier.

## Roadmap

The stated next-interface half-class exclusion is closed at author standing (tier 0; no independent review or Lean formalization). Establishing an all-time cumulative fuel budget in [[research/g0_cycles/nonone_returns/fuel_packets/_index|the fuel-packets sketch]] remains open.
